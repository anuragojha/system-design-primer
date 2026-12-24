# Design the data structures for a social network

*Note: This document links directly to relevant areas found in the [system design topics](../../../README.md#index-of-system-design-topics) to avoid duplication.  Refer to the linked content for general talking points, tradeoffs, and alternatives.*

## Step 1: Outline use cases and constraints

> Gather requirements and scope the problem.
> Ask questions to clarify use cases and constraints.
> Discuss assumptions.

Without an interviewer to address clarifying questions, we'll define some use cases and constraints.

### Use cases

#### We'll scope the problem to handle only the following use cases

* **User** searches for someone and sees the shortest path to the searched person
* **Service** has high availability

### Constraints and assumptions

#### State assumptions

* Traffic is not evenly distributed
    * Some searches are more popular than others, while others are only executed once
* Graph data won't fit on a single machine
* Graph edges are unweighted
* 100 million users
* 50 friends per user average
* 1 billion friend searches per month

Exercise the use of more traditional systems - don't use graph-specific solutions such as a graph database like [Neo4j](https://neo4j.com/) or graph traversal query languages like [Cypher](https://neo4j.com/docs/cypher-manual/current/) or [Gremlin](https://tinkerpop.apache.org/gremlin.html).

#### Calculate usage

**Clarify with your interviewer if you should run back-of-the-envelope usage calculations.**

* 5 billion directed friend entries (2.5 billion mutual friendships)
    * 100 million users * 50 friends per user average
* 400 search requests per second

Handy conversion guide:

* 2.5 million seconds per month
* 1 request per second = 2.5 million requests per month
* 40 requests per second = 100 million requests per month
* 400 requests per second = 1 billion requests per month

## Step 2: Create a high level design

> Outline a high level design with all important components.

![High level design of the data structures for a social network](../../../images/wxXyq2J.png)

## Step 3: Design core components

> Dive into details for each core component.

### Use case: User searches for someone and sees the shortest path to the searched person

**Clarify with your interviewer how much code you are expected to write**.

Without the constraint of millions of users (vertices) and billions of friend relationships (edges), we could solve this unweighted shortest path task with a general BFS approach:

```python
from collections import deque


class Graph(object):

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
```

We won't be able to fit all users on the same machine, we'll need to [shard](../../../README.md#sharding) users across **Person Servers** and access them with a **Lookup Service**.

* The **Client** sends a request to the **Web Server**, running as a [reverse proxy](../../../README.md#reverse-proxy-web-server)
* The **Web Server** forwards the request to the **Search API** server
* The **Search API** server forwards the request to the **User Graph Service**
* The **User Graph Service** does the following:
    * Uses the **Lookup Service** to find the **Person Server** where the current user's info is stored
    * Finds the appropriate **Person Server** to retrieve the current user's list of `friend_ids`
    * Runs a BFS search using the current user as the `source` and the current user's `friend_ids` as the ids for each `adjacent_node`
    * To get the `adjacent_node` from a given id:
        * The **User Graph Service** will *again* need to communicate with the **Lookup Service** to determine which **Person Server** stores the `adjacent_node` matching the given id (potential for optimization)

**Clarify with your interviewer how much code you should be writing**.

**Note**: Error handling is excluded below for simplicity.  Ask if you should code proper error handling.

**Lookup Service** implementation:

```python
class LookupService(object):

    def __init__(self):
        self.lookup = self._init_lookup()  # key: person_id, value: person_server

    def _init_lookup(self):
        return {}

    def lookup_person_server(self, person_id):
        return self.lookup.get(person_id)
```

**Person Server** implementation:

```python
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
```

**Person** implementation:

```python
class Person(object):

    def __init__(self, id, name, friend_ids=None):
        self.id = id
        self.name = name
        self.friend_ids = list(friend_ids) if friend_ids is not None else []
```

**User Graph Service** implementation:

```python
from collections import deque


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
```

We'll use a public [**REST API**](../../../README.md#representational-state-transfer-rest):

```
$ curl https://social.com/api/v1/friend_search?person_id=1234
```

Response:

```json
[
    {
        "person_id": "100",
        "name": "foo",
        "link": "https://social.com/foo"
    },
    {
        "person_id": "53",
        "name": "bar",
        "link": "https://social.com/bar"
    },
    {
        "person_id": "1234",
        "name": "baz",
        "link": "https://social.com/baz"
    }
]
```

For internal communications, we could use [Remote Procedure Calls](../../../README.md#remote-procedure-call-rpc).

## Step 4: Scale the design

> Identify and address bottlenecks, given the constraints.

![Scaled design of the data structures for a social network](../../../images/cdCv5g7.png)

**Important: Do not simply jump right into the final design from the initial design!**

State you would 1) **Benchmark/Load Test**, 2) **Profile** for bottlenecks 3) address bottlenecks while evaluating alternatives and trade-offs, and 4) repeat.  See [Design a system that scales to millions of users on AWS](../scaling_aws/README.md) as a sample on how to iteratively scale the initial design.

It's important to discuss what bottlenecks you might encounter with the initial design and how you might address each of them.  For example, what issues are addressed by adding a **Load Balancer** with multiple **Web Servers**?  **CDN**?  **Leader-Follower Replicas**?  What are the alternatives and **Trade-Offs** for each?

We'll introduce some components to complete the design and to address scalability issues (note that **Query API** in the scaled diagram corresponds to **Search API** from the high-level design).  Internal load balancers are not shown to reduce clutter.

*To avoid repeating discussions*, refer to the following [system design topics](../../../README.md#index-of-system-design-topics) for main talking points, tradeoffs, and alternatives:

* [DNS](../../../README.md#domain-name-system)
* [Load balancer](../../../README.md#load-balancer)
* [Horizontal scaling](../../../README.md#horizontal-scaling)
* [Web server (reverse proxy)](../../../README.md#reverse-proxy-web-server)
* [API server (application layer)](../../../README.md#application-layer)
* [Cache](../../../README.md#cache)
* [Consistency patterns](../../../README.md#consistency-patterns)
* [Availability patterns](../../../README.md#availability-patterns)

To address the constraint of 400 *average* read requests per second (higher at peak), person data can be served from a **Memory Cache** such as Redis or Memcached to reduce response times and to reduce traffic to downstream services.  This could be especially useful for people who do multiple searches in succession and for people who are well-connected.  Reading 1 MB sequentially from memory takes about 250 microseconds, while reading from SSD takes 4x and from disk takes 80x longer.<sup><a href="../../../README.md#latency-numbers-every-programmer-should-know">1</a></sup>

Below are further optimizations:

* Store complete or partial BFS traversals to speed up subsequent lookups in the **Memory Cache**
* Batch compute offline then store complete or partial BFS traversals to speed up subsequent lookups in a **NoSQL Database**
* Reduce machine jumps by batching together friend lookups hosted on the same **Person Server**
    * [Shard](../../../README.md#sharding) **Person Servers** by location to further improve this, as friends generally live closer to each other
* Run bidirectional BFS: search simultaneously from `source` and `dest`, always expanding whichever frontier is smaller (fewer outgoing `friend_ids`) to avoid high-degree hub explosion before merging the two paths when they meet
* Set a limit based on time or number of hops (reflecting small-world [degrees of separation](https://en.wikipedia.org/wiki/Six_degrees_of_separation)) before asking the user if they want to continue searching, as searching could take a considerable amount of time in some cases
* Use a **Graph Database** such as [Neo4j](https://neo4j.com/) with a graph traversal query language such as [Cypher](https://neo4j.com/docs/cypher-manual/current/) or [Gremlin](https://tinkerpop.apache.org/gremlin.html) (if there were no constraint preventing the use of **Graph Databases**)

## Additional talking points

> Additional topics to dive into, depending on the problem scope and time remaining.

### SQL scaling patterns

* [Read replicas](../../../README.md#leader-follower-replication)
* [Federation](../../../README.md#federation)
* [Sharding](../../../README.md#sharding)
* [Denormalization](../../../README.md#denormalization)
* [SQL Tuning](../../../README.md#sql-tuning)

### NoSQL

* [Key-value store](../../../README.md#key-value-store)
* [Document store](../../../README.md#document-store)
* [Wide column store](../../../README.md#wide-column-store)
* [Graph database](../../../README.md#graph-database)
* [SQL vs NoSQL](../../../README.md#sql-or-nosql)

### Caching

* Where to cache
    * [Client caching](../../../README.md#client-caching)
    * [CDN caching](../../../README.md#cdn-caching)
    * [Web server caching](../../../README.md#web-server-caching)
    * [Database caching](../../../README.md#database-caching)
    * [Application caching](../../../README.md#application-caching)
* What to cache
    * [Caching at the database query level](../../../README.md#caching-at-the-database-query-level)
    * [Caching at the object level](../../../README.md#caching-at-the-object-level)
* When to update the cache
    * [Cache-aside](../../../README.md#cache-aside)
    * [Write-through](../../../README.md#write-through)
    * [Write-behind (write-back)](../../../README.md#write-behind-write-back)
    * [Refresh ahead](../../../README.md#refresh-ahead)

### Asynchronism and microservices

* [Message queues](../../../README.md#message-queues)
* [Task queues](../../../README.md#task-queues)
* [Back pressure](../../../README.md#back-pressure)
* [Microservices](../../../README.md#microservices)

### Communications

* Discuss tradeoffs:
    * External communication with clients - [HTTP APIs following REST](../../../README.md#representational-state-transfer-rest)
    * Internal communications - [RPC](../../../README.md#remote-procedure-call-rpc)
* [Service discovery](../../../README.md#service-discovery)

### Security

Refer to the [security section](../../../README.md#security).

### Latency numbers

See [Latency numbers every programmer should know](../../../README.md#latency-numbers-every-programmer-should-know).

### Ongoing

* Continue benchmarking and monitoring your system to address bottlenecks as they come up
* Scaling is an iterative process
