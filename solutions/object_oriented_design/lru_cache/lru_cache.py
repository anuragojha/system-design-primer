class Node(object):

    def __init__(self, query, results):
        self.query = query
        self.results = results
        self.prev = None
        self.next = None


class LinkedList(object):

    def __init__(self):
        self.head = None
        self.tail = None

    def move_to_front(self, node):
        if node is None or node is self.head:
            return
        if node.prev is not None:
            node.prev.next = node.next
        if node.next is not None:
            node.next.prev = node.prev
        elif node is self.tail:
            self.tail = node.prev
        node.prev = None
        node.next = self.head
        if self.head is not None:
            self.head.prev = node
        else:
            self.tail = node
        self.head = node

    def append_to_front(self, node):
        if node is None:
            return
        node.prev = None
        node.next = self.head
        if self.head is not None:
            self.head.prev = node
        else:
            self.tail = node
        self.head = node

    def remove_from_tail(self):
        if self.tail is None:
            return None
        removed = self.tail
        if self.tail.prev is not None:
            self.tail = self.tail.prev
            self.tail.next = None
        else:
            self.head = None
            self.tail = None
        removed.prev = None
        removed.next = None
        return removed


class Cache(object):

    def __init__(self, MAX_SIZE):
        if isinstance(MAX_SIZE, bool) or not isinstance(MAX_SIZE, int):
            raise TypeError('MAX_SIZE must be an integer')
        if MAX_SIZE < 0:
            raise ValueError('MAX_SIZE must be non-negative')
        self.MAX_SIZE = MAX_SIZE
        self.size = 0
        self.lookup = {}  # key: query, value: node
        self.linked_list = LinkedList()

    def get(self, query):
        """Get the stored query result from the cache.

        Accessing a node updates its position to the front of the LRU list.
        """
        node = self.lookup.get(query)
        if node is None:
            return None
        self.linked_list.move_to_front(node)
        return node.results

    def set(self, results, query):
        """Set the result for the given query key in the cache.

        When updating an entry, updates its position to the front of the LRU list.
        If the entry is new and the cache is at capacity, removes the oldest entry
        before the new entry is added.
        """
        if self.MAX_SIZE == 0:
            return
        node = self.lookup.get(query)
        if node is not None:
            # Key exists in cache, update the value
            node.results = results
            self.linked_list.move_to_front(node)
        else:
            # Key does not exist in cache
            if self.size == self.MAX_SIZE:
                # Remove the oldest entry from the linked list and lookup
                if self.linked_list.tail is not None:
                    self.lookup.pop(self.linked_list.tail.query, None)
                    self.linked_list.remove_from_tail()
            else:
                self.size += 1
            # Add the new key and value
            new_node = Node(query, results)
            self.linked_list.append_to_front(new_node)
            self.lookup[query] = new_node
