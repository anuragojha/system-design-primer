class CircularArray(object):

    def __init__(self, items=None):
        self._items = list(items) if items is not None else []
        self._head = 0

    def _convert(self, index):
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError('CircularArray indices must be integers or slices')
        length = len(self._items)
        if index < 0:
            index += length
        if index < 0 or index >= length:
            raise IndexError('CircularArray index out of range')
        return (self._head + index) % length

    def rotate(self, shift_right):
        if not isinstance(shift_right, int) or isinstance(shift_right, bool):
            raise TypeError('shift_right must be an integer')
        if not self._items:
            return
        self._head = (self._head - shift_right) % len(self._items)

    def __len__(self):
        return len(self._items)

    def __getitem__(self, index):
        if isinstance(index, slice):
            return [
                self._items[self._convert(i)]
                for i in range(*index.indices(len(self._items)))
            ]
        return self._items[self._convert(index)]

    def __setitem__(self, index, value):
        if isinstance(index, slice):
            logical = list(self)
            logical[index] = value
            self._items = logical
            self._head = 0
            return
        self._items[self._convert(index)] = value

    def __iter__(self):
        for i in range(len(self._items)):
            yield self._items[self._convert(i)]

    def __repr__(self):
        return 'CircularArray({!r})'.format(list(self))
