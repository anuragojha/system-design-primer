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
    from .mint_snippets import (
        Budget,
        Categorizer,
        DefaultCategories,
        Transaction,
        seller_category_map,
    )
    from .mint_mapreduce import SpendingByCategory
except ImportError:
    try:
        from solutions.system_design.mint.mint_snippets import (
            Budget,
            Categorizer,
            DefaultCategories,
            Transaction,
            seller_category_map,
        )
        from solutions.system_design.mint.mint_mapreduce import SpendingByCategory
    except ImportError:
        from mint_snippets import (
            Budget,
            Categorizer,
            DefaultCategories,
            Transaction,
            seller_category_map,
        )
        from mint_mapreduce import SpendingByCategory


def _run_mrjob(job, lines):
    items = [(None, line.rstrip('\r\n')) for line in lines]
    for step in job.steps():
        mapped = []
        if step.mapper is not None:
            for key, value in items:
                for out_key, out_val in step.mapper(key, value):
                    json.dumps([out_key, out_val])
                    mapped.append((out_key, out_val))
        else:
            mapped = items
        if step.reducer is not None:
            grouped = defaultdict(list)
            key_map = {}
            for out_key, out_val in mapped:
                serialized_key = json.dumps(out_key, sort_keys=True)
                grouped[serialized_key].append(out_val)
                key_map[serialized_key] = out_key
            reduced = []
            for serialized_key in sorted(grouped):
                values_iter = (v for v in grouped[serialized_key])
                for red_key, red_val in step.reducer(key_map[serialized_key], values_iter):
                    json.dumps([red_key, red_val])
                    reduced.append((red_key, red_val))
            items = reduced
        else:
            items = mapped
    return items


class MinHeapStub(object):

    def __init__(self, top):
        self.top = top

    def peek_min(self):
        return self.top


class ConcreteSpendingByCategory(SpendingByCategory):

    def __init__(self, args=None, categorizer=None):
        self.notifications = []
        super(ConcreteSpendingByCategory, self).__init__(
            args=args, categorizer=categorizer)

    def calc_current_year_month(self):
        return '2016-01'

    def extract_year_month(self, timestamp):
        return timestamp[:7]

    def handle_budget_notifications(self, key, total):
        self.notifications.append((key, total))


class MintSnippetsTests(unittest.TestCase):

    def test_categorize_seeded_crowd_override_and_unknown_without_global_mutation(self):
        global_snapshot = dict(seller_category_map)
        local_map = {'Exxon': DefaultCategories.GAS}
        overrides = {'LocalCafe': MinHeapStub(DefaultCategories.FOOD)}
        categorizer = Categorizer(local_map, overrides)

        tx = Transaction('2016-01-02', 'Exxon', 50.0)
        self.assertEqual(tx.created_at, '2016-01-02')
        self.assertEqual(categorizer.categorize(tx), DefaultCategories.GAS)
        self.assertEqual(
            categorizer.categorize(Transaction('2016-01-03', 'LocalCafe', 12.5)),
            DefaultCategories.FOOD,
        )
        self.assertEqual(local_map['LocalCafe'], DefaultCategories.FOOD)
        self.assertEqual(seller_category_map, global_snapshot)
        self.assertIsNone(
            categorizer.categorize(Transaction('2016-01-04', 'UnknownShop', 9.0))
        )

    def test_budget_template_and_isolated_overrides(self):
        b1 = Budget(5000)
        b2 = Budget(5000)
        self.assertAlmostEqual(
            b1.categories_to_budget_map[DefaultCategories.HOUSING], 2000.0)
        b1.override_category_budget(DefaultCategories.FOOD, 600.0)
        self.assertAlmostEqual(
            b1.categories_to_budget_map[DefaultCategories.FOOD], 600.0)
        self.assertAlmostEqual(
            b2.categories_to_budget_map[DefaultCategories.FOOD], 1000.0)

    def test_spending_by_category_mapreduce_pipeline_and_cli_init(self):
        default_job = ConcreteSpendingByCategory(args=[])
        lines = [
            'user1\t2016-01-05\tTarget\t25',
            'user1\t2016-01-12\tTarget\t100',
            'user1\t2016-01-15\tExxon\t50',
            'user1\t2015-12-31\tTarget\t999',
            'user2\t2016-01-20\tTarget\t40',
        ]
        results = _run_mrjob(default_job, lines)
        self.assertEqual(
            results,
            [
                (('user1', '2016-01', 'gas'), 50.0),
                (('user1', '2016-01', 'shopping'), 125.0),
                (('user2', '2016-01', 'shopping'), 40.0),
            ],
        )
        self.assertEqual(len(default_job.notifications), 3)

    def test_readme_python_and_json_blocks_stay_in_sync(self):
        readme = Path(__file__).with_name('README.md').read_text(encoding='utf-8')
        py_blocks = re.findall(r'```python\n(.*?)```', readme, flags=re.S)
        self.assertGreaterEqual(len(py_blocks), 5)
        ns = {}
        for block in py_blocks:
            exec(compile(block, 'mint/README.md', 'exec'), ns)

        tx = ns['Transaction']('2016-01-01', 'Target', 25.0)
        cat = ns['Categorizer'](dict(ns['seller_category_map']), {})
        self.assertEqual(cat.categorize(tx), ns['DefaultCategories'].SHOPPING)

        class ReadmeJob(ns['SpendingByCategory']):
            def calc_current_year_month(self):
                return '2016-01'

            def extract_year_month(self, timestamp):
                return timestamp[:7]

            def handle_budget_notifications(self, key, total):
                pass

        job = ReadmeJob(args=[], categorizer=cat)
        self.assertEqual(
            _run_mrjob(job, ['user1\t2016-01-05\tTarget\t25']),
            [(('user1', '2016-01', 'shopping'), 25.0)],
        )

        for m in re.finditer(r"--data\s+'([^']+)'", re.sub(r'\\\n\s*', ' ', readme)):
            self.assertIsInstance(json.loads(m.group(1)), dict)


if __name__ == '__main__':
    unittest.main()
