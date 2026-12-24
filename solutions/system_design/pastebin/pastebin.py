# -*- coding: utf-8 -*-

from hashlib import md5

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


ALPHABET = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
BASE = len(ALPHABET)
URL_LENGTH = 7


def base_encode(num, base=BASE):
    if num == 0:
        return ALPHABET[0]
    digits = []
    while num > 0:
        num, remainder = divmod(num, base)
        digits.append(ALPHABET[remainder])
    digits.reverse()
    return ''.join(digits)


def generate_shortlink(ip_address, timestamp, url_length=URL_LENGTH):
    digest_int = int(
        md5((ip_address + timestamp).encode('utf-8')).hexdigest(), 16
    )
    return base_encode(digest_int % (BASE ** url_length)).rjust(
        url_length, ALPHABET[0]
    )


class HitCounts(MRJob):

    def extract_url(self, line):
        """Extract the generated url from the log line."""
        ...

    def extract_year_month(self, line):
        """Return the year and month portions of the timestamp."""
        ...

    def mapper(self, _, line):
        """Parse each log line, extract and transform relevant lines.

        Emit key value pairs of the form:

        (2016-01, url0), 1
        (2016-01, url0), 1
        (2016-01, url1), 1
        """
        url = self.extract_url(line)
        period = self.extract_year_month(line)
        yield (period, url), 1

    def reducer(self, key, values):
        """Sum values for each key.

        (2016-01, url0), 2
        (2016-01, url1), 1
        """
        yield key, sum(values)

    def steps(self):
        """Run the map and reduce steps."""
        return [
            MRStep(mapper=self.mapper,
                   reducer=self.reducer)
        ]


if __name__ == '__main__':
    HitCounts.run()
