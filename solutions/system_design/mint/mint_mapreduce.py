# -*- coding: utf-8 -*-

from enum import Enum

try:
    from mrjob.job import MRJob
    from mrjob.step import MRStep
except ImportError:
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

try:
    from .mint_snippets import (
        Categorizer,
        Transaction,
        seller_category_map,
    )
except ImportError:
    try:
        from solutions.system_design.mint.mint_snippets import (
            Categorizer,
            Transaction,
            seller_category_map,
        )
    except ImportError:
        from mint_snippets import (
            Categorizer,
            Transaction,
            seller_category_map,
        )


class SpendingByCategory(MRJob):

    def __init__(self, args=None, categorizer=None):
        super(SpendingByCategory, self).__init__(args=args)
        self.categorizer = categorizer or Categorizer(
            dict(seller_category_map), {})
        self.current_year_month = self.calc_current_year_month()

    def calc_current_year_month(self):
        """Return the current year and month."""
        ...

    def extract_year_month(self, timestamp):
        """Return the year and month portions of the timestamp."""
        ...

    def handle_budget_notifications(self, key, total):
        """Call notification API if nearing or exceeded budget."""
        ...

    def mapper(self, _, line):
        """Parse each log line, extract and transform relevant lines.

        Argument line will be of the form:

        user_id   timestamp   seller  amount

        Using the categorizer to convert seller to category,
        emit key value pairs of the form:

        (user_id, 2016-01, shopping), 25
        (user_id, 2016-01, shopping), 100
        (user_id, 2016-01, gas), 50
        """
        user_id, timestamp, seller, amount = line.split('\t')
        amount = float(amount)
        transaction = Transaction(timestamp, seller, amount)
        category = self.categorizer.categorize(transaction)
        if isinstance(category, Enum):
            category = category.name.lower()
        period = self.extract_year_month(timestamp)
        if period == self.current_year_month:
            yield (user_id, period, category), amount

    def reducer(self, key, values):
        """Sum values for each key.

        (user_id, 2016-01, shopping), 125
        (user_id, 2016-01, gas), 50
        """
        total = sum(values)
        self.handle_budget_notifications(key, total)
        yield key, total

    def steps(self):
        """Run the map and reduce steps."""
        return [
            MRStep(mapper=self.mapper,
                   reducer=self.reducer)
        ]


if __name__ == '__main__':
    SpendingByCategory.run()
