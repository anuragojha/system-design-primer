class CircularArray(object):

    def __init__(self, items=None):
        self._items = list(items) if items is not None else []
        self._head = 0

    def _convert(self, index):
        length = len(self._items)
        if index < 0:
            index += length
        if index < 0 or index >= length:
            raise IndexError('CircularArray index out of range')
        return (self._head + index) % length

    def rotate(self, shift_right):
        if not self._items:
            return
        self._head = (self._head - shift_right) % len(self._items)

    def __len__(self):
        return len(self._items)

    def __getitem__(self, index):
        return self._items[self._convert(index)]

    def __setitem__(self, index, value):
        self._items[self._convert(index)] = value

    def __iter__(self):
        for i in range(len(self._items)):
            yield self._items[self._convert(i)]

    def __repr__(self):
        return 'CircularArray({!r})'.format(list(self))
