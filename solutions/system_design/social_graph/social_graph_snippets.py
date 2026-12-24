# -*- coding: utf-8 -*-
from collections import deque
from enum import Enum


class State(Enum):
    unvisited = 0
    visited = 1


class Graph(object):

    def bfs(self, source, dest):
        if source is None or dest is None:
            return False
        queue = deque([source])
        # Keep identity-based visitation local to each search.
        visited_ids = {id(source)}
        while queue:
            node = queue.popleft()
            if dest is node:
                return True
            for adjacent_node in node.adj_nodes.values():
                if id(adjacent_node) not in visited_ids:
                    queue.append(adjacent_node)
                    visited_ids.add(id(adjacent_node))
        return False

    def shortest_path(self, source, dest):
        if source is None or dest is None:
            return None
        if source is dest:
            return [source.key]
        prev_node_keys = self._shortest_path(source, dest)
        if prev_node_keys is None:
            return None
        else:
            path_ids = [dest.key]
            prev_node_key = prev_node_keys[dest.key]
            while prev_node_key is not None:
                path_ids.append(prev_node_key)
                prev_node_key = prev_node_keys[prev_node_key]
            return path_ids[::-1]

    def _shortest_path(self, source, dest):
        queue = deque([source])
        prev_node_keys = {source.key: None}
        while queue:
            node = queue.popleft()
            if node is dest:
                return prev_node_keys
            for adj_node in node.adj_nodes.values():
                if adj_node.key not in prev_node_keys:
                    queue.append(adj_node)
                    prev_node_keys[adj_node.key] = node.key
        return None


class LookupService(object):

    def __init__(self):
        self.lookup = self._init_lookup()  # key: person_id, value: person_server

    def _init_lookup(self):
        return {}

    def lookup_person_server(self, person_id):
        return self.lookup.get(person_id)


class PersonServer(object):

    def __init__(self):
        self.people = {}  # key: person_id, value: person

    def add_person(self, person):
        self.people[person.id] = person

    def get_people(self, ids):
        results = []
        for id in ids:
            if id in self.people:
                results.append(self.people[id])
        return results


class Person(object):

    def __init__(self, id, name, friend_ids=None):
        self.id = id
        self.name = name
        self.friend_ids = list(friend_ids) if friend_ids is not None else []


class UserGraphService(object):

    def __init__(self, lookup_service):
        self.lookup_service = lookup_service

    def person(self, person_id):
        person_server = self.lookup_service.lookup_person_server(person_id)
        if person_server is None:
            return None
        people = person_server.get_people([person_id])
        return people[0] if people else None

    def shortest_path(self, source_key, dest_key):
        if source_key is None or dest_key is None:
            return None
        if source_key == dest_key:
            return [source_key]
        prev_node_keys = self._shortest_path(source_key, dest_key)
        if prev_node_keys is None:
            return None
        else:
            # Iterate through the path_ids backwards, starting at dest_key
            path_ids = [dest_key]
            prev_node_key = prev_node_keys[dest_key]
            while prev_node_key is not None:
                path_ids.append(prev_node_key)
                prev_node_key = prev_node_keys[prev_node_key]
            # Reverse the list since we iterated backwards
            return path_ids[::-1]

    def _shortest_path(self, source_key, dest_key):
        # Use the id to get the Person
        source = self.person(source_key)
        if source is None:
            return None
        # Update our bfs queue
        queue = deque([source])
        # prev_node_keys keeps track of each hop from
        # the source_key to the dest_key
        prev_node_keys = {source_key: None}
        # We'll use visited_ids to keep track of which nodes we've
        # visited, which can be different from a typical bfs where
        # this can be stored in the node itself
        visited_ids = {source.id}
        while queue:
            node = queue.popleft()
            if node.id == dest_key:
                return prev_node_keys
            prev_node = node
            for friend_id in node.friend_ids:
                if friend_id not in visited_ids:
                    visited_ids.add(friend_id)
                    friend_node = self.person(friend_id)
                    if friend_node is None:
                        continue
                    queue.append(friend_node)
                    prev_node_keys[friend_id] = prev_node.id
        return None
