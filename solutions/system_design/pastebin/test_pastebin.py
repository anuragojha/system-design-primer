# -*- coding: utf-8 -*-

from collections import defaultdict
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
    from .pastebin import (
        ALPHABET,
        BASE,
        HitCounts,
        URL_LENGTH,
        base_encode,
        generate_shortlink,
    )
except ImportError:
    try:
        from solutions.system_design.pastebin.pastebin import (
            ALPHABET,
            BASE,
            HitCounts,
            URL_LENGTH,
            base_encode,
            generate_shortlink,
        )
    except ImportError:
        from pastebin import (
            ALPHABET,
            BASE,
            HitCounts,
            URL_LENGTH,
            base_encode,
            generate_shortlink,
        )


class ConcreteHitCounts(HitCounts):

    def extract_url(self, line):
        return line.split()[1]

    def extract_year_month(self, line):
        return line.split()[0][:7]


class PastebinTests(unittest.TestCase):

    def test_base_encode_boundaries_and_zero_padding(self):
        self.assertEqual(base_encode(0), '0')
        self.assertEqual(base_encode(61), 'Z')
        self.assertEqual(base_encode(62), '10')
        self.assertEqual(base_encode(BASE ** URL_LENGTH - 1), 'Z' * URL_LENGTH)
        self.assertEqual(base_encode(0).rjust(URL_LENGTH, ALPHABET[0]), '0000000')
        self.assertEqual(base_encode(61).rjust(URL_LENGTH, ALPHABET[0]), '000000Z')

    def test_generate_shortlink_fixed_length_and_full_alphabet_prefix_coverage(self):
        first_chars = set()
        for i in range(1500):
            shortlink = generate_shortlink('192.0.2.1', str(i))
            self.assertEqual(len(shortlink), URL_LENGTH)
            self.assertTrue(all(ch in ALPHABET for ch in shortlink))
            first_chars.add(shortlink[0])
        self.assertEqual(len(first_chars), 62)

    def test_hit_counts_mapreduce(self):
        job = ConcreteHitCounts(args=[])
        lines = [
            '2016-01-02 /abc1234',
            '2016-01-19 /abc1234',
            '2016-01-20 /xyz9876',
        ]
        step = job.steps()[0]
        grouped = defaultdict(list)
        for line in lines:
            for key, val in step.mapper(None, line):
                grouped[key].append(val)
        reduced = {
            k: next(step.reducer(k, (v for v in vals)))[1]
            for k, vals in grouped.items()
        }
        self.assertEqual(
            reduced,
            {('2016-01', '/abc1234'): 2, ('2016-01', '/xyz9876'): 1},
        )

    def test_readme_python_and_json_blocks(self):
        readme = Path(__file__).with_name('README.md').read_text(encoding='utf-8')
        py_blocks = re.findall(r'```python\n(.*?)```', readme, flags=re.S)
        self.assertGreaterEqual(len(py_blocks), 3)
        ns = {
            'ip_address': '192.0.2.1',
            'timestamp': '2026-01-01T00:00:00Z',
        }
        for block in py_blocks:
            exec(compile(block, 'pastebin/README.md', 'exec'), ns)
        self.assertEqual(len(ns['url']), URL_LENGTH)
        self.assertEqual(
            ns['url'],
            generate_shortlink('192.0.2.1', '2026-01-01T00:00:00Z'),
        )

        json_blocks = re.findall(r'```(?:json)?\n(\{.*?\})\n```', readme, flags=re.S)
        self.assertGreaterEqual(len(json_blocks), 2)
        for block in json_blocks:
            self.assertIsInstance(json.loads(block), dict)
        for m in re.finditer(r"--data\s+'([^']+)'", re.sub(r'\\\n\s*', ' ', readme)):
            self.assertIsInstance(json.loads(m.group(1)), dict)


if __name__ == '__main__':
    unittest.main()
