# -*- coding: utf-8 -*-

try:
    from mrjob.job import MRJob
except ImportError:
    class MRJob(object):

        def __init__(self, args=None):
            self.args = [] if args is None else list(args)

        @classmethod
        def run(cls):
            cls(args=[])


class RemoveDuplicateUrls(MRJob):

    def mapper(self, _, line):
        yield line, 1

    def reducer(self, key, values):
        yield key, sum(values)


if __name__ == '__main__':
    RemoveDuplicateUrls.run()
