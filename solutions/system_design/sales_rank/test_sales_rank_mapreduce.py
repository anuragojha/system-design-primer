# -*- coding: utf-8 -*-

import json
import pathlib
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
    from .sales_rank_mapreduce import SalesRanker
except ImportError:
    try:
        from solutions.system_design.sales_rank.sales_rank_mapreduce import (
            SalesRanker,
        )
    except ImportError:
        from sales_rank_mapreduce import SalesRanker


class RecentSalesRanker(SalesRanker):

    def within_past_week(self, timestamp):
        return timestamp != 'expired'


def run_mapreduce_steps(job, lines):
    """Simulate MRJob steps with JSONProtocol bytewise lexicographical sort."""
    records = [(None, line) for line in lines]
    for step in job.steps():
        mapped = []
        for key, value in records:
            for out_key, out_val in step.mapper(key, value):
                mapped.append((json.dumps(out_key), json.dumps(out_val)))
        mapped.sort(key=lambda pair: pair[0])
        grouped = []
        for key_json, val_json in mapped:
            val = json.loads(val_json)
            if not grouped or grouped[-1][0] != key_json:
                grouped.append((key_json, [val]))
            else:
                grouped[-1][1].append(val)
        reduced = []
        for key_json, values in grouped:
            for out_key, out_val in step.reducer(json.loads(key_json), iter(values)):
                reduced.append((out_key, out_val))
        records = reduced
    return records


class SalesRankerTest(unittest.TestCase):

    SAMPLE_LINES = [
        't1\tproduct1\tcategory1\t2\t20.00\t1\t1',
        't2\tproduct1\tcategory2\t2\t20.00\t2\t2',
        't2\tproduct1\tcategory2\t1\t10.00\t2\t3',
        't3\tproduct2\tcategory1\t3\t7.00\t3\t4',
        't4\tproduct3\tcategory2\t7\t2.00\t4\t5',
        't5\tproduct4\tcategory1\t1\t5.00\t5\t6',
        'expired\tproduct4\tcategory1\t99\t495.00\t5\t7',
    ]

    EXPECTED_SAMPLE_OUTPUT = [
        (('category1', 1), 'product4'),
        (('category1', 2), 'product1'),
        (('category1', 3), 'product2'),
        (('category2', 3), 'product1'),
        (('category2', 7), 'product3'),
    ]

    def test_readme_sample_log_aggregates_and_sorts_by_category(self):
        output = run_mapreduce_steps(RecentSalesRanker(args=[]), self.SAMPLE_LINES)
        self.assertEqual(output, self.EXPECTED_SAMPLE_OUTPUT)

    def test_multi_digit_totals_sort_numerically_not_lexicographically(self):
        lines = [
            't1\tp_100\tcat1\t100\t100.00\t1\t1',
            't2\tp_10\tcat1\t10\t10.00\t1\t2',
            't3\tp_2\tcat1\t2\t2.00\t1\t3',
            't4\tp_1\tcat1\t1\t1.00\t1\t4',
            't5\tp_20\tcat1\t20\t20.00\t1\t5',
            't6\tp_100k\tcat1\t100000\t100.00\t1\t6',
            't7\tp_80k\tcat1\t80000\t80.00\t1\t7',
            't8\tp_90k\tcat1\t90000\t90.00\t1\t8',
        ]
        output = run_mapreduce_steps(RecentSalesRanker(args=[]), lines)
        self.assertEqual(
            output,
            [
                (('cat1', 1), 'p_1'),
                (('cat1', 2), 'p_2'),
                (('cat1', 10), 'p_10'),
                (('cat1', 20), 'p_20'),
                (('cat1', 100), 'p_100'),
                (('cat1', 80000), 'p_80k'),
                (('cat1', 90000), 'p_90k'),
                (('cat1', 100000), 'p_100k'),
            ],
        )

    def test_readme_snippet_and_json_blocks_match_module_behavior(self):
        readme = pathlib.Path(__file__).with_name('README.md').read_text(encoding='utf-8')
        snippet = re.search(r'```python\n(.*?)```', readme, re.S).group(1)
        namespace = {}
        exec(compile(snippet, 'sales_rank/README.md', 'exec'), namespace)

        class ReadmeSalesRanker(namespace['SalesRanker']):
            def within_past_week(self, timestamp):
                return timestamp != 'expired'

        output = run_mapreduce_steps(ReadmeSalesRanker(args=[]), self.SAMPLE_LINES)
        self.assertEqual(output, self.EXPECTED_SAMPLE_OUTPUT)

        json_blocks = re.findall(r'```(?:json)?\n(\[.*?\])\n```', readme, flags=re.S)
        self.assertGreaterEqual(len(json_blocks), 1)
        for block in json_blocks:
            parsed = json.loads(block)
            self.assertIsInstance(parsed, list)


if __name__ == '__main__':
    unittest.main()
