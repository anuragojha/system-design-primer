# Design the Twitter timeline and search

*Note: This document links directly to relevant areas found in the [system design topics](../../../README.md#index-of-system-design-topics) to avoid duplication.  Refer to the linked content for general talking points, tradeoffs, and alternatives.*

**Design the Facebook feed** and **Design Facebook search** are similar questions.

## Step 1: Outline use cases and constraints

> Gather requirements and scope the problem.
> Ask questions to clarify use cases and constraints.
> Discuss assumptions.

Without an interviewer to address clarifying questions, we'll define some use cases and constraints.

### Use cases

#### We'll scope the problem to handle only the following use cases

* **User** posts a tweet
    * **Service** pushes tweets to followers, sending push notifications and emails
* **User** views the user timeline (activity from the user)
* **User** views the home timeline (activity from people the user is following)
* **User** searches keywords
* **Service** has high availability

#### Out of scope

* **Service** pushes tweets to the Twitter Firehose and other streams
* **Service** strips out tweets based on users' visibility settings
    * Hide @reply if the user is not also following the person being replied to
    * Respect 'hide retweets' setting
* Analytics

### Constraints and assumptions

#### State assumptions

General

* Traffic is not evenly distributed
* Posting a tweet should be fast
    * Fanning out a tweet to all of your followers should be fast, unless you have millions of followers
* 100 million active users
* 500 million tweets per day or 15 billion tweets per month
    * Each tweet averages a fanout of 10 deliveries
    * 5 billion total tweets delivered on fanout per day
    * 150 billion tweets delivered on fanout per month
* 250 billion read requests per month
* 10 billion searches per month

Timeline

* Viewing the timeline should be fast
* Twitter is more read heavy than write heavy
    * Optimize for fast reads of tweets
* Ingesting tweets is write heavy

Search

* Searching should be fast
* Search is read-heavy

#### Calculate usage

**Clarify with your interviewer if you should run back-of-the-envelope usage calculations.**

* Size per tweet:
    * `tweet_id` - 8 bytes
    * `user_id` - 8 bytes
    * `created_at` and metadata - ~24 bytes
    * `text` - ~280 bytes (up to 280 UTF-8 characters for standard tweets)
    * Structured tweet record total: ~320 bytes (~4.8 TB/month in SQL/cache)
    * `media` - ~10 KB average across all tweets (most tweets are text-only; photos/videos stored in **Object Store**)
    * Total with media: ~10 KB
* 150 TB of new tweet content (dominated by media in **Object Store**) per month
    * 10 KB per tweet * 500 million tweets per day * 30 days per month
    * 5.4 PB of new tweet content in 3 years (~173 TB of structured tweet records)
* ~850 GB of **Memory Cache** for active users' home timelines
    * 100 million active users * 500 cached timeline entries * 17 bytes per Redis timeline entry (`tweet_id` + `user_id` + `meta`)
* 100 thousand read requests per second on average (2x-5x higher at peak)
    * 250 billion read requests per month * (400 requests per second / 1 billion requests per month)
* 6,000 tweets per second on average
    * 15 billion tweets per month * (400 requests per second / 1 billion requests per month)
* 60 thousand tweets delivered on fanout per second on average
    * 150 billion tweets delivered on fanout per month * (400 requests per second / 1 billion requests per month)
* 4,000 search requests per second on average
    * 10 billion searches per month * (400 requests per second / 1 billion requests per month)

Handy conversion guide:

* 2.5 million seconds per month
* 1 request per second = 2.5 million requests per month
* 40 requests per second = 100 million requests per month
* 400 requests per second = 1 billion requests per month

## Step 2: Create a high level design

> Outline a high level design with all important components.

![High level design of the Twitter timeline and search (or Facebook feed and search)](../../../images/48tEA2j.png)

## Step 3: Design core components

> Dive into details for each core component.

### Use case: User posts a tweet

We could store the user's own tweets to populate the user timeline (activity from the user) in a [relational database](../../../README.md#relational-database-management-system-rdbms).  We should discuss the [use cases and tradeoffs between choosing SQL or NoSQL](../../../README.md#sql-or-nosql).

Delivering tweets and building the home timeline (activity from people the user is following) is trickier.  Fanning out tweets to all followers (60 thousand tweets delivered on fanout per second) will overload a traditional [relational database](../../../README.md#relational-database-management-system-rdbms).  We'll probably want to choose a data store with fast writes such as a **NoSQL database** or **Memory Cache**.  Reading 1 MB sequentially from memory takes about 250 microseconds, while reading from SSD takes 4x and from disk takes 80x longer.<sup><a href="../../../README.md#latency-numbers-every-programmer-should-know">1</a></sup>

We could store media such as photos or videos on an **Object Store**.

* The **Client** posts a tweet to the **Web Server**, running as a [reverse proxy](../../../README.md#reverse-proxy-web-server)
* The **Web Server** forwards the request to the **Write API** server
* The **Write API** stores the tweet in the user's timeline on a **SQL database**
* The **Write API** contacts the **Fan Out Service**, which does the following:
    * Queries the **User Graph Service** to find the user's followers stored in the **Memory Cache**
    * Stores the tweet in the *home timeline of the user's followers* in a **Memory Cache**
        * O(n) operation:  1,000 followers = 1,000 lookups and inserts
    * Stores the tweet in the **Search Service** to enable fast searching
    * Stores media in the **Object Store**
    * Uses the **Notification Service** to send out push notifications to followers:
        * Uses a **Queue** (not pictured) to asynchronously send out notifications

**Clarify with your interviewer how much code you are expected to write**.

The `tweets` table in the **SQL Database** could have the following structure (using 64-bit `bigint` IDs such as Snowflake IDs, since 500 million tweets/day would overflow a 32-bit signed `int` in under 5 days):

```
id bigint NOT NULL
user_id bigint NOT NULL
created_at datetime NOT NULL
status varchar(280) NOT NULL
media_url varchar(255)
PRIMARY KEY(id)
FOREIGN KEY(user_id) REFERENCES users(id)
```

We'll create a composite [index](../../../README.md#use-good-indices) on `(user_id, created_at)` to speed up user-timeline queries without scanning the entire table.

If our **Memory Cache** is Redis, we could use a native Redis list with the following structure:

```
           tweet n+2                   tweet n+1                   tweet n
| 8 bytes   8 bytes  1 byte | 8 bytes   8 bytes  1 byte | 8 bytes   8 bytes  1 byte |
| tweet_id  user_id  meta   | tweet_id  user_id  meta   | tweet_id  user_id  meta   |
```

The new tweet would be placed in the **Memory Cache**, which populates the user's home timeline (activity from people the user is following).

We'll use a public [**REST API**](../../../README.md#representational-state-transfer-rest):

```
$ curl -X POST --data '{ "user_id": "123", "auth_token": "ABC123", \
    "status": "hello world!", "media_ids": "ABC987" }' \
    https://twitter.com/api/v1/tweet
```

Response:

```json
{
    "created_at": "Wed Sep 05 00:37:15 +0000 2012",
    "status": "hello world!",
    "tweet_id": "987",
    "user_id": "123"
}
```

For internal communications, we could use [Remote Procedure Calls](../../../README.md#remote-procedure-call-rpc).

### Use case: User views the home timeline

* The **Client** sends a home timeline `GET` request to the **Web Server**
* The **Web Server** forwards the request to the **Read API** server
* The **Read API** server contacts the **Timeline Service**, which does the following:
    * Gets the timeline data stored in the **Memory Cache**, containing tweet ids and user ids - O(1) for a fixed page size *k*
    * Queries the **Tweet Info Service** with a [multiget](https://redis.io/docs/latest/commands/mget/) to obtain additional info about the tweet ids - O(k)
    * Queries the **User Info Service** with a multiget to obtain additional info about the user ids - O(k)

REST API:

```
$ curl https://twitter.com/api/v1/home_timeline?user_id=123
```

Response:

```json
[
    {
        "user_id": "456",
        "tweet_id": "123",
        "status": "foo"
    },
    {
        "user_id": "789",
        "tweet_id": "456",
        "status": "bar"
    },
    {
        "user_id": "789",
        "tweet_id": "579",
        "status": "baz"
    }
]
```

### Use case: User views the user timeline

* The **Client** sends a user timeline `GET` request to the **Web Server**
* The **Web Server** forwards the request to the **Read API** server
* The **Read API** retrieves the user timeline from the **SQL Database**

The REST API would be similar to the home timeline, except all tweets would come from the user as opposed to the people the user is following.

### Use case: User searches keywords

* The **Client** sends a search request to the **Web Server**
* The **Web Server** forwards the request to the **Search API** server
* The **Search API** contacts the **Search Service**, which does the following:
    * Parses/tokenizes the input query, determining what needs to be searched
        * Removes markup
        * Breaks up the text into terms
        * Fixes typos
        * Normalizes capitalization
        * Converts the query to use boolean operations
    * Queries the **Search Cluster** (e.g., [Lucene](https://lucene.apache.org/)) for the results:
        * [Scatter-gathers](https://www.enterpriseintegrationpatterns.com/patterns/messaging/BroadcastAggregate.html) across each shard in the cluster to find matching results for the query
        * Merges, ranks, sorts, and returns the results

REST API:

```
$ curl https://twitter.com/api/v1/search?query=hello+world
```

The response would be similar to that of the home timeline, except for tweets matching the given query.

## Step 4: Scale the design

> Identify and address bottlenecks, given the constraints.

![Scaled design of the Twitter timeline and search (or Facebook feed and search)](../../../images/jrUBAF7.png)

**Important: Do not simply jump right into the final design from the initial design!**

State you would 1) **Benchmark/Load Test**, 2) **Profile** for bottlenecks 3) address bottlenecks while evaluating alternatives and trade-offs, and 4) repeat.  See [Design a system that scales to millions of users on AWS](../scaling_aws/README.md) as a sample on how to iteratively scale the initial design.

It's important to discuss what bottlenecks you might encounter with the initial design and how you might address each of them.  For example, what issues are addressed by adding a **Load Balancer** with multiple **Web Servers**?  **CDN**?  **Leader-Follower Replicas**?  What are the alternatives and **Trade-Offs** for each?

We'll introduce some components to complete the design and to address scalability issues.  Internal load balancers are not shown to reduce clutter.

*To avoid repeating discussions*, refer to the following [system design topics](../../../README.md#index-of-system-design-topics) for main talking points, tradeoffs, and alternatives:

* [DNS](../../../README.md#domain-name-system)
* [CDN](../../../README.md#content-delivery-network)
* [Load balancer](../../../README.md#load-balancer)
* [Horizontal scaling](../../../README.md#horizontal-scaling)
* [Web server (reverse proxy)](../../../README.md#reverse-proxy-web-server)
* [API server (application layer)](../../../README.md#application-layer)
* [Cache](../../../README.md#cache)
* [Relational database management system (RDBMS)](../../../README.md#relational-database-management-system-rdbms)
* [SQL write leader-follower failover](../../../README.md#fail-over) (labeled **SQL Write Master-Slave** in the diagram)
* [Leader-follower replication](../../../README.md#leader-follower-replication)
* [Consistency patterns](../../../README.md#consistency-patterns)
* [Availability patterns](../../../README.md#availability-patterns)

The **Fan Out Service** is a potential bottleneck.  Twitter users with millions of followers could take several minutes to have their tweets go through the fanout process.  This could lead to race conditions with @replies to the tweet, which we could mitigate by re-ordering the tweets at serve time.

We could also use a hybrid push/pull approach and avoid fanning out tweets on write from highly-followed (celebrity) users.  Instead, at read time, the **Timeline Service** can check which highly-followed accounts the viewer follows (via the **User Graph Service**), fetch those users' cached **user timelines** (from **Memory Cache** or **SQL Read Replicas**), merge them with the viewer's precomputed **home timeline**, and re-order the tweets at serve time.

Additional optimizations include:

* Keep only several hundred tweets for each home timeline in the **Memory Cache**
* Keep only active users' home timeline info in the **Memory Cache**
    * If a user was not previously active in the past 30 days, we could rebuild the timeline from the **SQL Database**
        * Query the **User Graph Service** to determine who the user is following
        * Get the tweets from the **SQL Database** and add them to the **Memory Cache**
* Store only a month of tweets in the **Tweet Info Service**
* Store only active users in the **User Info Service**
* The **Search Cluster** would likely need to keep the tweets in memory to keep latency low

We'll also want to address the bottleneck with the **SQL Database**.

Although the **Memory Cache** should reduce the load on the database, it is unlikely the **SQL Read Replicas** alone would be enough to handle the cache misses.  We'll probably need to employ additional SQL scaling patterns.

The high volume of writes would overwhelm a single **SQL Write Master-Slave**, also pointing to a need for additional scaling techniques.

* [Federation](../../../README.md#federation)
* [Sharding](../../../README.md#sharding)
* [Denormalization](../../../README.md#denormalization)
* [SQL Tuning](../../../README.md#sql-tuning)

We should also consider moving some data to a **NoSQL Database**.

## Additional talking points

> Additional topics to dive into, depending on the problem scope and time remaining.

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
