# -*- coding: utf-8 -*-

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


class SalesRanker(MRJob):

    def within_past_week(self, timestamp):
        """Return True if timestamp is within past week, False otherwise."""
        ...

    def mapper(self, _, line):
        """Parse each log line, extract and transform relevant lines.

        Emit key value pairs of the form:

        (category1, product1), 2
        (category2, product1), 2
        (category2, product1), 1
        (category1, product2), 3
        (category2, product3), 7
        (category1, product4), 1
        """
        timestamp, product_id, category_id, quantity, total_price, seller_id, \
            buyer_id = line.split('\t')
        if self.within_past_week(timestamp):
            yield (category_id, product_id), int(quantity)

    def reducer(self, key, values):
        """Sum values for each key.

        (category1, product1), 2
        (category2, product1), 3
        (category1, product2), 3
        (category2, product3), 7
        (category1, product4), 1
        """
        yield key, sum(values)

    def mapper_sort(self, key, value):
        """Construct zero-padded key to ensure proper numeric sorting.

        Transform key and value to the form:

        (category1, '0000000002'), product1
        (category2, '0000000003'), product1
        (category1, '0000000003'), product2
        (category2, '0000000007'), product3
        (category1, '0000000001'), product4

        MapReduce's shuffle/sort phase orders serialized keys
        lexicographically, so zero-padding quantities ensures multi-digit
        totals sort numerically:

        (category1, '0000000001'), product4
        (category1, '0000000002'), product1
        (category1, '0000000003'), product2
        (category2, '0000000003'), product1
        (category2, '0000000007'), product3
        """
        category_id, product_id = key
        quantity = value
        yield (category_id, f'{quantity:010d}'), product_id

    def reducer_identity(self, key, values):
        category_id, quantity = key
        for value in values:
            yield (category_id, int(quantity)), value

    def steps(self):
        """Run the map and reduce steps."""
        return [
            MRStep(mapper=self.mapper,
                   reducer=self.reducer),
            MRStep(mapper=self.mapper_sort,
                   reducer=self.reducer_identity),
        ]


if __name__ == '__main__':
    SalesRanker.run()
