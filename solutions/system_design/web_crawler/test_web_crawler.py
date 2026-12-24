"""Unit tests for Crawler, PagesDataStore lifecycle, and RemoveDuplicateUrls MapReduce job."""
import hashlib
import json
from pathlib import Path
import re
import sys
import types
import unittest


def _ensure_mrjob():
    try:
        import mrjob.job  # noqa: F401
        import mrjob.step  # noqa: F401
    except ImportError:
        mrjob_mod = types.ModuleType('mrjob')
        job_mod = types.ModuleType('mrjob.job')
        step_mod = types.ModuleType('mrjob.step')

        class MRStep(object):
            def __init__(self, mapper=None, combiner=None, reducer=None):
                self.mapper = mapper
                self.combiner = combiner
                self.reducer = reducer

        class MRJob(object):
            def __init__(self, args=None):
                self.args = [] if args is None else list(args)

            def steps(self):
                return [MRStep(mapper=getattr(self, 'mapper', None),
                               combiner=getattr(self, 'combiner', None),
                               reducer=getattr(self, 'reducer', None))]

            @classmethod
            def run(cls):
                cls(args=[])

        job_mod.MRJob = MRJob
        step_mod.MRStep = MRStep
        mrjob_mod.job = job_mod
        mrjob_mod.step = step_mod
        sys.modules.setdefault('mrjob', mrjob_mod)
        sys.modules.setdefault('mrjob.job', job_mod)
        sys.modules.setdefault('mrjob.step', step_mod)


_ensure_mrjob()

try:
    from .web_crawler_snippets import (
        Crawler,
        Page,
        PagesDataStore,
    )
    from .web_crawler_mapreduce import RemoveDuplicateUrls
except ImportError:
    try:
        from solutions.system_design.web_crawler.web_crawler_snippets import (
            Crawler,
            Page,
            PagesDataStore,
        )
        from solutions.system_design.web_crawler.web_crawler_mapreduce import (
            RemoveDuplicateUrls,
        )
    except ImportError:
        from web_crawler_snippets import Crawler, Page, PagesDataStore
        from web_crawler_mapreduce import RemoveDuplicateUrls


class InMemoryQueue(object):

    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)


class InMemoryPagesDataStore(PagesDataStore):

    def __init__(self, pages_by_url):
        super(InMemoryPagesDataStore, self).__init__(db={})
        self.pages_by_url = pages_by_url
        self.links_to_crawl = {}
        self.crawled_links = {}

    def add_link_to_crawl(self, url, priority=1):
        if url not in self.crawled_links and url not in self.links_to_crawl:
            self.links_to_crawl[url] = priority

    def remove_link_to_crawl(self, url):
        self.links_to_crawl.pop(url, None)

    def reduce_priority_link_to_crawl(self, url):
        if url in self.links_to_crawl:
            new_priority = self.links_to_crawl[url] - 1
            if new_priority <= 0:
                del self.links_to_crawl[url]
            else:
                self.links_to_crawl[url] = new_priority

    def extract_max_priority_page(self):
        if not self.links_to_crawl:
            return None
        url = max(self.links_to_crawl, key=self.links_to_crawl.get)
        template = self.pages_by_url[url]
        return Page(template.url, template.contents, list(template.child_urls))

    def insert_crawled_link(self, url, signature):
        self.crawled_links[url] = signature

    def crawled_similar(self, signature):
        return signature in self.crawled_links.values()


class ContentHashCrawler(Crawler):

    def create_signature(self, page):
        return hashlib.sha256(page.contents.encode("utf-8")).hexdigest()


class CrawlerTests(unittest.TestCase):

    def test_crawl_handles_cycles_and_duplicate_content_without_infinite_loop(self):
        pages = {
            "https://a.com": Page("https://a.com", "alpha content", ["https://b.com", "https://mirror-a.com"]),
            "https://b.com": Page("https://b.com", "beta content", ["https://a.com"]),
            "https://mirror-a.com": Page("https://mirror-a.com", "alpha content", ["https://c.com"]),
            "https://c.com": Page("https://c.com", "gamma content", []),
        }
        store = InMemoryPagesDataStore(pages)
        store.add_link_to_crawl("https://a.com", priority=2)
        rev_queue = InMemoryQueue()
        doc_queue = InMemoryQueue()

        crawler = ContentHashCrawler(store, rev_queue, doc_queue)
        crawler.crawl()

        crawled_urls = [p.url for p in rev_queue.items]
        self.assertEqual(crawled_urls, ["https://a.com", "https://b.com"])
        self.assertEqual([p.url for p in doc_queue.items], crawled_urls)
        self.assertNotIn("https://mirror-a.com", store.crawled_links)
        self.assertEqual(store.links_to_crawl, {})

    def test_readme_crawler_snippets_and_json_parity(self):
        readme = Path(__file__).with_name("README.md").read_text(encoding="utf-8")
        blocks = [b.split("```", 1)[0] for b in readme.split("```python\n")[1:]]
        self.assertEqual(len(blocks), 4)
        namespace = {}
        for block in blocks:
            exec(compile(block, "web_crawler/README.md", "exec"), namespace)
        self.assertIn("PagesDataStore", namespace)
        self.assertIn("Page", namespace)
        self.assertIn("Crawler", namespace)
        self.assertIn("RemoveDuplicateUrls", namespace)

        class ReadmeHashCrawler(namespace["Crawler"]):
            def create_signature(self, page):
                return hashlib.sha256(page.contents.encode("utf-8")).hexdigest()

        pages = {
            "https://a.com": namespace["Page"]("https://a.com", "alpha", ["https://dup-a.com"]),
            "https://dup-a.com": namespace["Page"]("https://dup-a.com", "alpha", ["https://a.com"]),
        }
        store = InMemoryPagesDataStore(pages)
        store.add_link_to_crawl("https://a.com", priority=2)
        rev_queue = InMemoryQueue()
        doc_queue = InMemoryQueue()
        ReadmeHashCrawler(store, rev_queue, doc_queue).crawl()
        self.assertEqual([p.url for p in rev_queue.items], ["https://a.com"])
        self.assertEqual(store.links_to_crawl, {})

        json_blocks = re.findall(r'```(?:json)?\n(\[.*?\])\n```', readme, flags=re.S)
        self.assertEqual(len(json_blocks), 1)
        self.assertEqual(len(json.loads(json_blocks[0])), 3)


class RemoveDuplicateUrlsTests(unittest.TestCase):

    def test_mapreduce_deduplicates_urls_and_sums_counts(self):
        job = RemoveDuplicateUrls(args=[])
        raw_urls = [
            "https://a.com",
            "https://b.com",
            "https://a.com",
            "https://a.com",
        ]
        grouped = {}
        for url in raw_urls:
            for key, count in job.mapper(None, url):
                grouped.setdefault(key, []).append(count)
        reduced = dict(
            out
            for key, counts in grouped.items()
            for out in job.reducer(key, (c for c in counts))
        )
        self.assertEqual(reduced, {"https://a.com": 3, "https://b.com": 1})


if __name__ == "__main__":
    unittest.main()
