*[English](README.md) ∙ [日本語](README-ja.md) ∙ [简体中文](README-zh-Hans.md) ∙ [繁體中文](README-zh-TW.md) | [العَرَبِيَّة‎](https://github.com/donnemartin/system-design-primer/issues/170) ∙ [বাংলা](https://github.com/donnemartin/system-design-primer/issues/220) ∙ [Português do Brasil](https://github.com/donnemartin/system-design-primer/issues/40) ∙ [Deutsch](https://github.com/donnemartin/system-design-primer/issues/186) ∙ [ελληνικά](https://github.com/donnemartin/system-design-primer/issues/130) ∙ [עברית](https://github.com/donnemartin/system-design-primer/issues/272) ∙ [Italiano](https://github.com/donnemartin/system-design-primer/issues/104) ∙ [한국어](https://github.com/donnemartin/system-design-primer/issues/102) ∙ [فارسی](https://github.com/donnemartin/system-design-primer/issues/110) ∙ [Polski](https://github.com/donnemartin/system-design-primer/issues/68) ∙ [русский язык](https://github.com/donnemartin/system-design-primer/issues/87) ∙ [Español](https://github.com/donnemartin/system-design-primer/issues/136) ∙ [ภาษาไทย](https://github.com/donnemartin/system-design-primer/issues/187) ∙ [Türkçe](https://github.com/donnemartin/system-design-primer/issues/39) ∙ [tiếng Việt](https://github.com/donnemartin/system-design-primer/issues/127) ∙ [Français](https://github.com/donnemartin/system-design-primer/issues/250) | [Add Translation](https://github.com/donnemartin/system-design-primer/issues/28)*

**Help [translate](TRANSLATIONS.md) this guide!**

# The System Design Primer

<p align="center">
  <img src="images/jj3A5N8.png" />
  <br/>
</p>

## Motivation

> Learn how to design large-scale systems.
>
> Prep for the system design interview.

### Learn how to design large-scale systems

Learning how to design scalable systems will help you become a better engineer.

System design is a broad topic.  There are a **vast number of resources scattered throughout the web** on system design principles.

This repo is an **organized collection** of resources to help you learn how to build systems at scale.

### Learn from the open source community

This is a continually updated, open source project.

[Contributions](#contributing) are welcome!

### Prep for the system design interview

In addition to coding interviews, system design is a **required component** of the **technical interview process** at many tech companies.

**Practice common system design interview questions** and **compare** your results with **sample solutions**: discussions, code, and diagrams.

Additional topics for interview prep:

* [Study guide](#study-guide)
* [How to approach a system design interview question](#how-to-approach-a-system-design-interview-question)
* [System design interview questions, **with solutions**](#system-design-interview-questions-with-solutions)
* [Object-oriented design interview questions, **with solutions**](#object-oriented-design-interview-questions-with-solutions)
* [Additional system design interview questions](#additional-system-design-interview-questions)

## Anki flashcards

<p align="center">
  <img src="images/zdCAkB3.png" />
  <br/>
</p>

The provided [Anki flashcard decks](https://apps.ankiweb.net/) use spaced repetition to help you retain key system design concepts.  Download the raw `.apkg` files before importing them into Anki.

* [System design deck](resources/flash_cards/System%20Design.apkg?raw=true)
* [System design exercises deck](resources/flash_cards/System%20Design%20Exercises.apkg?raw=true)
* [Object-oriented design exercises deck](resources/flash_cards/OO%20Design.apkg?raw=true)

Great for use while on-the-go.

### Coding Resource: Interactive Coding Challenges

Looking for resources to help you prep for the [**Coding Interview**](https://github.com/donnemartin/interactive-coding-challenges)?

<p align="center">
  <img src="images/b4YtAEN.png" />
  <br/>
</p>

Check out the sister repo [**Interactive Coding Challenges**](https://github.com/donnemartin/interactive-coding-challenges), which contains an additional Anki deck:

* [Coding deck](https://raw.githubusercontent.com/donnemartin/interactive-coding-challenges/master/anki_cards/Coding.apkg)

## Contributing

> Learn from the community.

Feel free to submit pull requests to help:

* Fix errors
* Improve sections
* Add new sections
* [Translate](https://github.com/donnemartin/system-design-primer/issues/28)

Content that needs some polishing is placed [under development](#under-development).

Review the [Contributing Guidelines](CONTRIBUTING.md).

## Index of system design topics

> Summaries of various system design topics, including pros and cons.  **Everything is a trade-off**.
>
> Each section contains links to more in-depth resources.

<p align="center">
  <img src="images/jrUBAF7.png" />
  <br/>
</p>

* [System design topics: start here](#system-design-topics-start-here)
    * [Step 1: Review the scalability video lecture](#step-1-review-the-scalability-video-lecture)
    * [Step 2: Review the scalability article](#step-2-review-the-scalability-article)
    * [Next steps](#next-steps)
* [Performance vs scalability](#performance-vs-scalability)
* [Latency vs throughput](#latency-vs-throughput)
* [Availability vs consistency](#availability-vs-consistency)
    * [CAP theorem](#cap-theorem)
        * [CP - consistency and partition tolerance](#cp---consistency-and-partition-tolerance)
        * [AP - availability and partition tolerance](#ap---availability-and-partition-tolerance)
        * [Limitations of the CAP theorem](#limitations-of-the-cap-theorem)
* [Consistency patterns](#consistency-patterns)
    * [Weak consistency](#weak-consistency)
    * [Eventual consistency](#eventual-consistency)
    * [Strong consistency](#strong-consistency)
* [Availability patterns](#availability-patterns)
    * [Fail-over](#fail-over)
        * [Active-passive](#active-passive)
        * [Active-active](#active-active)
    * [Replication](#replication)
        * [Leader-follower and leader-leader](#leader-follower-and-leader-leader)
    * [Availability in numbers](#availability-in-numbers)
        * [99.9% availability - three 9s](#999-availability---three-9s)
        * [99.99% availability - four 9s](#9999-availability---four-9s)
        * [Availability in parallel vs in sequence](#availability-in-parallel-vs-in-sequence)
* [Domain name system](#domain-name-system)
* [Content delivery network](#content-delivery-network)
    * [Push CDNs](#push-cdns)
    * [Pull CDNs](#pull-cdns)
* [Load balancer](#load-balancer)
    * [Layer 4 load balancing](#layer-4-load-balancing)
    * [Layer 7 load balancing](#layer-7-load-balancing)
    * [Consistent hashing](#consistent-hashing)
    * [Horizontal scaling](#horizontal-scaling)
* [Reverse proxy (web server)](#reverse-proxy-web-server)
    * [Load balancer vs reverse proxy](#load-balancer-vs-reverse-proxy)
* [Application layer](#application-layer)
    * [Microservices](#microservices)
    * [Service discovery](#service-discovery)
    * [Architecture patterns](#architecture-patterns)
* [Database](#database)
    * [Relational database management system (RDBMS)](#relational-database-management-system-rdbms)
        * [Leader-follower replication](#leader-follower-replication)
        * [Leader-leader replication](#leader-leader-replication)
        * [Federation](#federation)
        * [Sharding](#sharding)
        * [Denormalization](#denormalization)
        * [SQL tuning](#sql-tuning)
    * [NoSQL](#nosql)
        * [Key-value store](#key-value-store)
        * [Document store](#document-store)
        * [Wide column store](#wide-column-store)
        * [Graph database](#graph-database)
    * [SQL or NoSQL](#sql-or-nosql)
* [Cache](#cache)
    * [Client caching](#client-caching)
    * [CDN caching](#cdn-caching)
    * [Web server caching](#web-server-caching)
    * [Database caching](#database-caching)
    * [Application caching](#application-caching)
    * [Caching at the database query level](#caching-at-the-database-query-level)
    * [Caching at the object level](#caching-at-the-object-level)
    * [When to update the cache](#when-to-update-the-cache)
        * [Cache-aside](#cache-aside)
        * [Write-through](#write-through)
        * [Write-behind (write-back)](#write-behind-write-back)
        * [Refresh-ahead](#refresh-ahead)
    * [Cache failure modes and mitigations](#cache-failure-modes-and-mitigations)
* [Asynchronism](#asynchronism)
    * [Message queues](#message-queues)
    * [Task queues](#task-queues)
    * [Back pressure](#back-pressure)
    * [Idempotent operations](#idempotent-operations)
    * [Transactional outbox pattern](#transactional-outbox-pattern)
* [Communication](#communication)
    * [Hypertext transfer protocol (HTTP)](#hypertext-transfer-protocol-http)
    * [Real-time and server-push communication](#real-time-and-server-push-communication)
    * [Transmission control protocol (TCP)](#transmission-control-protocol-tcp)
    * [User datagram protocol (UDP)](#user-datagram-protocol-udp)
    * [Remote procedure call (RPC)](#remote-procedure-call-rpc)
    * [Representational state transfer (REST)](#representational-state-transfer-rest)
    * [RPC and REST calls comparison](#rpc-and-rest-calls-comparison)
* [Security](#security)
    * [Authentication and authorization](#authentication-and-authorization)
    * [Secure input handling](#secure-input-handling)
    * [Secure output handling](#secure-output-handling)
    * [Protect data in transit](#protect-data-in-transit)
    * [Protect data at rest](#protect-data-at-rest)
    * [API and network edge protection](#api-and-network-edge-protection)
* [Rate limiting](#rate-limiting)
    * [Rate-limiting algorithms](#rate-limiting-algorithms)
    * [Distributed rate limiting](#distributed-rate-limiting)
* [Cost-aware system design](#cost-aware-system-design)
    * [Pricing model taxonomy](#pricing-model-taxonomy)
    * [Per-seat vs per-call: break-even analysis](#per-seat-vs-per-call-break-even-analysis)
    * [Fan-out and per-call cost](#fan-out-and-per-call-cost)
    * [Cap-and-shed patterns for metered APIs](#cap-and-shed-patterns-for-metered-apis)
        * [Token-bucket rate limiter (client-side)](#token-bucket-rate-limiter-client-side)
        * [Spend circuit-breaker](#spend-circuit-breaker)
        * [Shedding strategies (least to most user impact)](#shedding-strategies-least-to-most-user-impact)
    * [Flat-rate contracts vs pay-per-call](#flat-rate-contracts-vs-pay-per-call)
    * [Cost-allocation tagging](#cost-allocation-tagging)
    * [Cloud infrastructure cost drivers](#cloud-infrastructure-cost-drivers)
* [Appendix](#appendix)
    * [Powers of two table](#powers-of-two-table)
    * [Latency numbers every programmer should know](#latency-numbers-every-programmer-should-know)
        * [Latency numbers visualized](#latency-numbers-visualized)
    * [Additional system design interview questions](#additional-system-design-interview-questions)
    * [Real world architectures](#real-world-architectures)
    * [Company architectures](#company-architectures)
    * [Company engineering blogs](#company-engineering-blogs)
* [Under development](#under-development)
* [Credits](#credits)
* [Contact info](#contact-info)
* [License](#license)

## Study guide

> Suggested topics to review based on your interview timeline (short, medium, long).

![Imgur](images/OfVllex.png)

**Q: For interviews, do I need to know everything here?**

**A: No, you don't need to know everything here to prepare for the interview**.

What you are asked in an interview depends on variables such as:

* How much experience you have
* What your technical background is
* What positions you are interviewing for
* Which companies you are interviewing with
* Luck

More experienced candidates are generally expected to know more about system design.  Architects or team leads might be expected to know more than individual contributors.  Top tech companies are likely to have one or more design interview rounds.

Start broad and go deeper in a few areas.  It helps to know a little about various key system design topics.  Adjust the following guide based on your timeline, experience, what positions you are interviewing for, and which companies you are interviewing with.

* **Short timeline** - Aim for **breadth** with system design topics.  Practice by solving **some** interview questions.
* **Medium timeline** - Aim for **breadth** and **some depth** with system design topics.  Practice by solving **many** interview questions.
* **Long timeline** - Aim for **breadth** and **more depth** with system design topics.  Practice by solving **most** interview questions.

| | Short | Medium | Long |
|---|---|---|---|
| Read through the [System design topics](#index-of-system-design-topics) to get a broad understanding of how systems work | :+1: | :+1: | :+1: |
| Read through a few articles in the [Company engineering blogs](#company-engineering-blogs) for the companies you are interviewing with | :+1: | :+1: | :+1: |
| Read through a few [Real world architectures](#real-world-architectures) | :+1: | :+1: | :+1: |
| Review [How to approach a system design interview question](#how-to-approach-a-system-design-interview-question) | :+1: | :+1: | :+1: |
| Work through [System design interview questions with solutions](#system-design-interview-questions-with-solutions) | Some | Many | Most |
| Work through [Object-oriented design interview questions with solutions](#object-oriented-design-interview-questions-with-solutions) | Some | Many | Most |
| Review [Additional system design interview questions](#additional-system-design-interview-questions) | Some | Many | Most |

## How to approach a system design interview question

> How to tackle a system design interview question.

The system design interview is an **open-ended conversation**.  You are expected to lead it.

You can use the following steps to guide the discussion.  To help solidify this process, work through the [System design interview questions with solutions](#system-design-interview-questions-with-solutions) section using the following steps.

### Step 1: Outline use cases, constraints, and assumptions

Gather requirements and scope the problem.  Ask questions to clarify use cases and constraints.  Discuss assumptions.

* Who is going to use it?
* How are they going to use it?
* How many users are there?
* What does the system do?
* What are the inputs and outputs of the system?
* How much data do we expect to handle?
* How many requests per second do we expect?
* What is the expected read to write ratio?
* What is the peak traffic?
* What are the latency, availability, and consistency requirements?

### Step 2: Create a high level design

Outline a high level design with all important components.

* Sketch the main components and connections
* Justify your ideas

### Step 3: Design core components

Dive into details for each core component.  For example, if you were asked to [design a URL shortening service](solutions/system_design/pastebin/README.md), discuss:

* Generating and storing a unique short key for the full URL
    * [MD5](solutions/system_design/pastebin/README.md)/SHA-256 truncation with [Base62](solutions/system_design/pastebin/README.md) encoding (requires collision handling) vs unique ID generation (distributed counter / Snowflake encoded in Base62, collision-free)
    * SQL or NoSQL
    * Database schema
* Translating a short URL to the full URL
    * Database/cache lookup and HTTP redirect (`301` permanent for browser caching vs `302` temporary for click analytics)
* API and object-oriented design

### Step 4: Scale the design

Identify and address bottlenecks, given the constraints.  For example, do you need the following to address scalability issues?

* Load balancer
* Horizontal scaling
* Caching
* Database sharding

Discuss potential solutions and trade-offs.  Everything is a trade-off.  Address bottlenecks using [principles of scalable system design](#index-of-system-design-topics).

### Back-of-the-envelope calculations

You might be asked to do some estimates by hand.  Refer to the [Appendix](#appendix) for the following resources:

* [Use back of the envelope calculations](https://highscalability.com/google-pro-tip-use-back-of-the-envelope-calculations-to-choo/)
* [Powers of two table](#powers-of-two-table)
* [Latency numbers every programmer should know](#latency-numbers-every-programmer-should-know)

### Source(s) and further reading

Check out the following links to get a better idea of what to expect:

* [How to ace a systems design interview](https://web.archive.org/web/20210505130322/https://www.palantir.com/2011/10/how-to-rock-a-systems-design-interview/)
* [The system design interview](https://www.hiredintech.com/system-design/)
* [Intro to Architecture and Systems Design Interviews](https://www.youtube.com/watch?v=ZgdS0EUmn70)
* [System design template](https://leetcode.com/discuss/career/229177/My-System-Design-Template)

## System design interview questions with solutions

> Common system design interview questions with sample discussions, code, and diagrams.
>
> Solutions linked to content in the `solutions/` folder.

| Question | |
|---|---|
| Design Pastebin.com (or Bit.ly) | [Solution](solutions/system_design/pastebin/README.md) |
| Design the Twitter timeline and search (or Facebook feed and search) | [Solution](solutions/system_design/twitter/README.md) |
| Design a web crawler | [Solution](solutions/system_design/web_crawler/README.md) |
| Design Mint.com | [Solution](solutions/system_design/mint/README.md) |
| Design the data structures for a social network | [Solution](solutions/system_design/social_graph/README.md) |
| Design a key-value store for a search engine | [Solution](solutions/system_design/query_cache/README.md) |
| Design Amazon's sales ranking by category feature | [Solution](solutions/system_design/sales_rank/README.md) |
| Design a system that scales to millions of users on AWS | [Solution](solutions/system_design/scaling_aws/README.md) |
| Add a system design question | [Contribute](#contributing) |

### Design Pastebin.com (or Bit.ly)

[View exercise and solution](solutions/system_design/pastebin/README.md)

![Imgur](images/4edXG0T.png)

### Design the Twitter timeline and search (or Facebook feed and search)

[View exercise and solution](solutions/system_design/twitter/README.md)

![Imgur](images/jrUBAF7.png)

### Design a web crawler

[View exercise and solution](solutions/system_design/web_crawler/README.md)

![Imgur](images/bWxPtQA.png)

### Design Mint.com

[View exercise and solution](solutions/system_design/mint/README.md)

![Imgur](images/V5q57vU.png)

### Design the data structures for a social network

[View exercise and solution](solutions/system_design/social_graph/README.md)

![Imgur](images/cdCv5g7.png)

### Design a key-value store for a search engine

[View exercise and solution](solutions/system_design/query_cache/README.md)

![Imgur](images/4j99mhe.png)

### Design Amazon's sales ranking by category feature

[View exercise and solution](solutions/system_design/sales_rank/README.md)

![Imgur](images/MzExP06.png)

### Design a system that scales to millions of users on AWS

[View exercise and solution](solutions/system_design/scaling_aws/README.md)

![Imgur](images/jj3A5N8.png)

## Object-oriented design interview questions with solutions

> Common object-oriented design interview questions with sample discussions and code.
>
> Solutions linked to content in the `solutions/` folder.

| Question | |
|---|---|
| Design a hash map | [Solution](solutions/object_oriented_design/hash_table/hash_map.ipynb) |
| Design a least recently used cache | [Solution](solutions/object_oriented_design/lru_cache/lru_cache.ipynb) |
| Design a call center | [Solution](solutions/object_oriented_design/call_center/call_center.ipynb) |
| Design a deck of cards | [Solution](solutions/object_oriented_design/deck_of_cards/deck_of_cards.ipynb) |
| Design a parking lot | [Solution](solutions/object_oriented_design/parking_lot/parking_lot.ipynb) |
| Design a chat server | [Solution](solutions/object_oriented_design/online_chat/online_chat.ipynb) |
| Design a circular array | [Solution](solutions/object_oriented_design/circular_array/circular_array.ipynb) |
| Add an object-oriented design question | [Contribute](#contributing) |

## System design topics: start here

New to system design?

First, you'll need a basic understanding of common principles, learning about what they are, how they are used, and their pros and cons.

### Step 1: Review the scalability video lecture

[Scalability Lecture at Harvard](https://www.youtube.com/watch?v=-W9F__D3oY4)

* Topics covered:
    * Vertical scaling
    * Horizontal scaling
    * Caching
    * Load balancing
    * Database replication
    * Database partitioning
* Newer companion lecture: [CS50W Lecture 8 - Scalability and Security](https://www.youtube.com/watch?v=6PWTxRGh_dk) (adds autoscaling, HTTPS, public-key cryptography, XSS, and CSRF)

### Step 2: Review the scalability article

[Scalability](https://lecloud.tumblr.com/tagged/scalability/chrono)

* Topics covered:
    * [Clones](https://lecloud.tumblr.com/post/7295452622/scalability-for-dummies-part-1-clones)
    * [Databases](https://lecloud.tumblr.com/post/7994751381/scalability-for-dummies-part-2-database)
    * [Caches](https://lecloud.tumblr.com/post/9246290032/scalability-for-dummies-part-3-cache)
    * [Asynchronism](https://lecloud.tumblr.com/post/9699762917/scalability-for-dummies-part-4-asynchronism)

### Next steps

Next, we'll look at high-level trade-offs:

* **Performance** vs **scalability**
* **Latency** vs **throughput**
* **Availability** vs **consistency**

Keep in mind that **everything is a trade-off**.

Then we'll dive into more specific topics such as DNS, CDNs, and load balancers.

## Performance vs scalability

A service is **scalable** if it results in increased **performance** in a manner proportional to resources added. Generally, increasing performance means serving more units of work, but it can also be to handle larger units of work, such as when datasets grow.<sup><a href="https://www.allthingsdistributed.com/2006/03/a_word_on_scalability.html">1</a></sup>

Another way to look at performance vs scalability:

* If you have a **performance** problem, your system is slow for a single user.
* If you have a **scalability** problem, your system is fast for a single user but slow under heavy load.

### Source(s) and further reading

* [A word on scalability](https://www.allthingsdistributed.com/2006/03/a_word_on_scalability.html)
* [Scalability, availability, stability, patterns](https://speakerdeck.com/jboner/scalability-availability-and-stability-patterns/)
* [The Scale Cube](https://microservices.io/articles/scalecube.html)

## Latency vs throughput

**Latency** is the time to perform some action or to produce some result.

**Throughput** is the number of such actions or results per unit of time.

Generally, you should aim for **maximal throughput** with **acceptable latency**:

* **Measure tail latency (`p95`, `p99`, `p99.9`), not averages** - Averages hide outliers; when a user request fans out across multiple backend services in parallel, the slowest downstream call dominates end-to-end latency.
* **Queueing and batching trade-offs** - As resource utilization approaches 100%, queueing delays cause tail latency to spike nonlinearly even before throughput peaks; conversely, batching increases throughput at the cost of higher per-item latency.

### Source(s) and further reading

* [The tail at scale (Jeff Dean & Luiz André Barroso)](https://research.google/pubs/the-tail-at-scale/)
* [Difference between throughput and latency](https://aws.amazon.com/compare/the-difference-between-throughput-and-latency/)

## Availability vs consistency

### CAP theorem

<p align="center">
  <img src="images/bgLMI2u.png" />
  <br/>
  <i><a href="https://robertgreiner.com/cap-theorem-revisited/">Source: CAP theorem revisited</a></i>
</p>

In a distributed data store, the CAP theorem characterizes three guarantees—and proves that **during a network partition**, a system cannot simultaneously guarantee both linearizable consistency and total availability:

* **Consistency** - Every read receives the most recent write or an error
* **Availability** - Every request received by a non-failing node receives a non-error response, without guarantee that it contains the most recent write
* **Partition Tolerance** - The system continues to operate despite arbitrary message loss or delay between nodes due to network partitions

*Networks aren't reliable, so distributed systems must tolerate partitions.  When a partition occurs, you must trade off consistency against availability.*

#### CP - consistency and partition tolerance

Waiting for a response from the partitioned node might result in a timeout or error if quorum cannot be reached.  CP is a good choice if your business needs require atomic (linearizable) reads and writes.

#### AP - availability and partition tolerance

Responses return the most readily available version of the data on any reachable node, which might be stale.  Writes might take some time to propagate and reconcile when the partition heals.

AP is a good choice if the business needs allow for [eventual consistency](#eventual-consistency) or when the system must keep accepting requests despite network partitions.

#### Limitations of the CAP theorem

CAP uses narrow formal definitions: **consistency** means [linearizability](https://en.wikipedia.org/wiki/Linearizability) (not ACID consistency), and **availability** means every non-failing node returns a non-error response (not general uptime).  In practice, many systems (e.g., Cassandra, DynamoDB) offer tunable consistency per operation rather than fitting strictly into CP or AP.  Moreover, systems trade off consistency vs. latency even during normal operation without partitions—captured by the [PACELC theorem](https://en.wikipedia.org/wiki/PACELC_theorem): if there is a **P**artition, choose **A**vailability or **C**onsistency; **E**lse, choose **L**atency or **C**onsistency (e.g., Dynamo-style stores often default to `PA/EL`, whereas consensus-backed stores like Spanner choose `PC/EC`).

### Source(s) and further reading

* [CAP theorem revisited](https://robertgreiner.com/cap-theorem-revisited/)
* [A plain english introduction to CAP theorem](http://ksat.me/a-plain-english-introduction-to-cap-theorem)
* [CAP FAQ](https://github.com/henryr/cap-faq)
* [The CAP theorem](https://www.youtube.com/watch?v=k-Yaq8AHlFA)
* [Please stop calling databases CP or AP](https://martin.kleppmann.com/2015/05/11/please-stop-calling-databases-cp-or-ap.html)

## Consistency patterns

With multiple copies of the same data, we are faced with options on how to synchronize them so clients have a consistent view of the data.  Recall the definition of consistency from the [CAP theorem](#cap-theorem) - Every read receives the most recent write or an error.

### Weak consistency

After a write, reads may or may not see it.  A best-effort approach is taken with no convergence guarantee if updates are lost in transit.

Weak consistency works well in real-time, loss-tolerant use cases such as VoIP, live video chat/streaming, and real-time multiplayer games (e.g., over UDP).  For example, if you lose reception for a few seconds on a phone call, regaining connection continues from the live stream rather than replaying dropped audio.  Unreplicated best-effort caches can similarly lose entries on eviction or node restart unless backed by an authoritative store.

### Eventual consistency

If no new updates are made to a given data item, all replicas will **eventually converge** to the same value.  Data is replicated asynchronously: staleness may be milliseconds in healthy low-latency databases (such as Amazon DynamoDB default reads or Apache Cassandra) or minutes to hours in heavily cached hierarchies such as DNS.

Eventual consistency works well in highly available, low-latency systems, but concurrent writes to different replicas require conflict resolution (e.g., last-write-wins, version vectors, or CRDTs).  Many systems layer intermediate client-centric guarantees onto asynchronous replication:

* **Read-your-writes** - A client always sees its own prior updates (e.g., by routing a user's own profile reads to the leader shortly after an edit).
* **Monotonic reads** - Once a client observes a version, subsequent reads never return an older version from a more-lagging replica.
* **Causal consistency** - Operations that are causally related are seen by every node in the same order.

### Strong consistency

After a write completes, any subsequent read will observe that write (formalized for single-object operations as **linearizability**).  Writes are coordinated synchronously across a **quorum (majority)** of replicas—typically using a consensus protocol such as Raft or Paxos—or served directly through a single authoritative leader.

Strong consistency is seen in coordination services and distributed SQL systems (such as etcd, ZooKeeper, and Google Cloud Spanner), as well as single-node file systems and RDBMS reads routed to the primary.  Note that standard RDBMS asynchronous read replicas serve *eventually consistent* reads, and default SQL transaction isolation levels (`Read Committed`, `Repeatable Read`) are distinct from linearizability.  Strong consistency simplifies application logic when strict ordering or invariants are required, at the cost of higher write latency and reduced availability during partitions.

### Source(s) and further reading

* [Eventually consistent (Werner Vogels)](https://www.allthingsdistributed.com/2008/12/eventually_consistent.html)
* [Transactions across data centers](https://snarfed.org/s/transactions_across_datacenters_io.html)
* [Consistency models (Jepsen)](https://jepsen.io/consistency)

## Availability patterns

There are two complementary patterns to support high availability: **fail-over** and **replication**.

### Fail-over

#### Active-passive

With active-passive fail-over, heartbeats or health checks monitor the active server while a passive server waits on standby.  If the active server fails, the passive server takes over—either by claiming a floating virtual IP (VIP) or by having a load balancer, DNS, or service-discovery layer reroute traffic.

The length of downtime depends on whether the passive server is already running in 'hot' standby, scaled down in 'warm' standby, or needs to boot from 'cold' standby.  Only the active server handles traffic.

Active-passive fail-over can also be referred to as leader-follower fail-over.

#### Active-active

In active-active, multiple servers handle traffic simultaneously, spreading load across them and absorbing a node's traffic if it fails.

Public-facing active-active deployments typically route traffic through health-checked DNS, Anycast, or a global load balancer; internal-facing deployments typically sit behind an internal load balancer or service-discovery layer so application code does not hardcode server addresses.

Stateless active-active servers operate symmetrically with no leader, whereas stateful active-active fail-over (also referred to as leader-leader fail-over) requires write coordination or conflict resolution.

<a id="disadvantages-failover"></a>

#### Disadvantage(s): fail-over

* Fail-over adds more hardware and additional complexity.
* There is a potential for loss of data if the active system fails before any newly written data can be replicated to the passive.
* Stateful active-passive systems require built-in fail-over coordination (such as leader election, quorum, or fencing/STONITH); bolting on an external fail-over trigger without it risks split-brain and data corruption.

### Replication

#### Leader-follower and leader-leader

This topic is further discussed in the [Database](#database) section:

* [Leader-follower replication](#leader-follower-replication)
* [Leader-leader replication](#leader-leader-replication)

### Availability in numbers

Availability is often quantified by uptime (or downtime) as a percentage of time the service is available.  Availability is generally measured in number of 9s--a service with 99.99% availability is described as having four 9s.

Note: Values below assume a 365.2425-day Gregorian year (average month = 30.4369 days).

#### 99.9% availability - three 9s

| Duration            | Acceptable downtime |
|---------------------|---------------------|
| Downtime per year   | 8h 45min 57s        |
| Downtime per month  | 43min 49.7s         |
| Downtime per week   | 10min 4.8s          |
| Downtime per day    | 1min 26.4s          |

#### 99.99% availability - four 9s

| Duration            | Acceptable downtime |
|---------------------|---------------------|
| Downtime per year   | 52min 35.7s         |
| Downtime per month  | 4min 23s            |
| Downtime per week   | 1min 0.5s           |
| Downtime per day    | 8.6s                |

#### Availability in parallel vs in sequence

If a service consists of multiple components prone to failure (assuming independent component failures), the service's overall availability depends on whether the components are in sequence or in parallel.

##### In sequence

Overall availability decreases when two components with availability < 100% are in sequence:

```
Availability (Total) = Availability (Foo) * Availability (Bar)
```

If both `Foo` and `Bar` each had 99.9% availability, their total availability in sequence would be 99.8%.

##### In parallel

Overall availability increases when two components with availability < 100% are in parallel:

```
Availability (Total) = 1 - (1 - Availability (Foo)) * (1 - Availability (Bar))
```

If both `Foo` and `Bar` each had 99.9% availability, their theoretical availability in parallel would be 99.9999%.  In practice, realized availability is lower because failures are often **correlated** (e.g., bad config/code deployments, shared power or region outages, or cascading overload when the surviving node absorbs 2x traffic) and the load balancer or fail-over mechanism sits **in sequence** with the parallel pair.

## Domain name system

<p align="center">
  <img src="images/IOyLj4i.jpg" />
  <br/>
  <i><a href="https://www.slideshare.net/slideshow/dns-security-presentation-issa/40894222">Source: DNS security presentation</a></i>
</p>

A Domain Name System (DNS) translates a domain name such as `www.example.com` to an IP address.

DNS is hierarchical: recursive resolvers (operated by ISPs or public providers such as `1.1.1.1` and `8.8.8.8`) query on a client's behalf across **root name servers**, **top-level domain (TLD) name servers** (e.g., `.com`), and the domain's **authoritative name servers**.  Recursive resolvers, OSes, and browsers cache responses up to each record's [time to live (TTL)](https://en.wikipedia.org/wiki/Time_to_live), trading faster lookups and lower authoritative load against propagation delay when IPs change.

* **NS record (name server)** - Specifies the authoritative DNS servers for a domain or subdomain.
* **MX record (mail exchange)** - Specifies the mail servers responsible for accepting email for a domain.
* **A / AAAA record (address)** - Points a domain name to an IPv4 (`A`) or IPv6 (`AAAA`) address.
* **CNAME record (canonical name)** - Aliases one domain name to another canonical domain name (e.g., `www.example.com` to `example.com`), which resolvers follow until reaching an `A` or `AAAA` record.  Per [RFC 1912](https://www.rfc-editor.org/rfc/rfc1912), a `CNAME` cannot be placed at the zone apex (`example.com`) because it cannot coexist with `SOA` and `NS` records; managed DNS providers offer extensions such as [Route 53 `ALIAS` records](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-choosing-alias-non-alias.html), `ANAME` records, or CNAME flattening for apex domains.

Services such as [Cloudflare](https://www.cloudflare.com/products/dns/) and [Route 53](https://aws.amazon.com/route53/) provide managed authoritative DNS.  Some DNS services can route traffic through various policies:

* [Weighted round-robin](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-weighted.html)
    * Drain traffic away from servers under maintenance
    * Balance across clusters of varying capacity
    * Canary deployments and A/B testing
* [Latency-based](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-latency.html)
* [Geolocation-based](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geo.html)

### Disadvantage(s): DNS

* Accessing a DNS server introduces a slight lookup delay, although mitigated by multi-layer TTL caching (and conversely, long TTLs slow down DNS-based fail-over).
* Operating resilient global DNS infrastructure is complex and generally handled by [root/TLD registry operators](https://www.iana.org/domains/root/servers), ISPs, and managed DNS providers.
* Authoritative DNS providers have come under large-scale [DDoS attacks](https://web.archive.org/web/20200625183317/https://dyn.com/blog/dyn-analysis-summary-of-friday-october-21-attack/), making sites unreachable by hostname even when origin servers are healthy (mitigated by [Anycast](https://en.wikipedia.org/wiki/Anycast) DNS and redundant DNS providers).

### Source(s) and further reading

* [DNS architecture](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd197427(v=ws.10))
* [What is DNS?](https://www.cloudflare.com/learning/dns/what-is-dns/)
* [Wikipedia](https://en.wikipedia.org/wiki/Domain_Name_System)
* [DNS articles](https://support.dnsimple.com/categories/dns/)

## Content delivery network

<p align="center">
  <img src="images/h9TAuGI.jpg" />
  <br/>
  <i><a href="https://web.archive.org/web/20170612032245/https://www.creative-artworks.eu/why-use-a-content-delivery-network-cdn/">Source: Why use a CDN</a></i>
</p>

A content delivery network (CDN) is a globally distributed network of edge proxy servers (Points of Presence, or PoPs), serving content from locations close to the user.  Static assets such as HTML/CSS/JS, images, and video segments are cached at the edge, while modern CDNs (such as Amazon CloudFront, Cloudflare, and Fastly) also accelerate dynamic APIs via edge TLS termination, HTTP/2 and HTTP/3 multiplexing, persistent origin connections, DDoS/WAF protection, and edge compute.  DNS resolution or [Anycast](https://en.wikipedia.org/wiki/Anycast) routing directs clients to a nearby edge PoP.

Serving content from CDNs can significantly improve performance in two ways:

* Users receive content from edge locations close to them (reducing RTT and TLS handshake latency)
* Your origin servers do not have to serve requests that the CDN fulfills from cache

### Push CDNs

Push CDNs receive new content whenever changes occur on your server or build pipeline.  You upload assets directly to the CDN (or origin object storage) and configure expiration or explicit invalidation.  Content is uploaded only when it is new or changed, minimizing origin request traffic, but maximizing CDN storage.

Sites with a small amount of traffic or content that changes infrequently work well with push CDNs, since assets are placed once rather than re-fetched after cache eviction.

### Pull CDNs

Pull CDNs fetch content from your origin server on a cache miss when the first user in a region requests it, resulting in higher latency on the initial miss until cached at the edge.

A [time-to-live (TTL)](https://en.wikipedia.org/wiki/Time_to_live) (typically via `Cache-Control` headers) determines how long content is cached.  Pull CDNs minimize edge storage by keeping only hot content cached, though simultaneous misses across many edge PoPs can trigger origin traffic spikes unless mitigated with request coalescing and tiered caching (an **Origin Shield**).

Sites with heavy traffic work well with pull CDNs, as origin load stays low once popular assets warm the edge caches.

### Disadvantage(s): CDN

* CDN egress and invalidation costs can be significant depending on traffic volume, although this should be weighed against origin bandwidth and compute savings.
* If you overwrite a file in place on the origin server, a pull CDN can continue serving the cached copy until its TTL expires (e.g., updating a file 2 minutes into a 10-minute TTL leaves stale content live for up to 8 minutes).  Mitigate this with content-hashed filenames (cache busting, e.g., `app.8f3a2c.js` with `Cache-Control: immutable`) or explicit cache-purge APIs.
* Using a dedicated CDN asset domain (e.g., `cdn.example.com`) requires rewriting asset URLs and configuring CORS headers, unless the CDN proxies the primary domain directly.

### Source(s) and further reading

* [Globally distributed content delivery](https://figshare.com/articles/Globally_distributed_content_delivery/6605972)
* [The differences between push and pull CDNs](https://www.geeksforgeeks.org/system-design/pull-cdn-vs-push-cdn/)
* [Wikipedia](https://en.wikipedia.org/wiki/Content_delivery_network)

## Load balancer

<p align="center">
  <img src="images/h81n9iK.png" />
  <br/>
  <i><a href="https://horicky.blogspot.com/2010/10/scalable-system-design-patterns.html">Source: Scalable system design patterns</a></i>
</p>

Load balancers distribute incoming client requests across computing resources such as application servers and databases.  Typically, the load balancer returns the backend response to the client (though high-throughput L4 setups using **Direct Server Return (DSR)** allow backends to reply directly to clients).  Load balancers are effective at:

* Preventing requests from going to unhealthy servers (via active/passive health checks)
* Preventing overloading individual resources
* Helping to eliminate a single point of failure

Load balancers can be implemented with dedicated hardware appliances (expensive), software proxies such as HAProxy, NGINX, or [Envoy](https://www.envoyproxy.io/docs/envoy/latest/intro/what_is_envoy), or managed cloud services (e.g., AWS ALB/NLB).

Additional benefits include:

* **TLS (SSL) termination** - Decrypt incoming requests and encrypt responses at the edge so backend servers offload TLS handshakes
    * Centralizes [X.509 certificate](https://en.wikipedia.org/wiki/X.509) management on trusted private networks (zero-trust environments may still re-encrypt or use mTLS to backends)
* **Session persistence** - Issue cookies or hash client attributes to route a client's requests to the same backend instance when local state is required

To protect against failures, it's common to deploy redundant load balancers in [active-passive](#active-passive) or [active-active](#active-active) mode.

Load balancers operate at either [Layer 4](#layer-4-load-balancing) or [Layer 7](#layer-7-load-balancing) of the OSI model and can route traffic using algorithms such as:

* Random (or power-of-two random choices)
* Least connections / least response time
* Session/cookies
* [Round-robin or weighted round-robin](https://nginx.org/en/docs/http/load_balancing.html)
* [Consistent hashing](#consistent-hashing)

### Layer 4 load balancing

Layer 4 load balancers inspect [transport layer](#communication) metadata (protocol, source/destination IP addresses, and ports) without parsing application payloads.  They forward packets to and from the selected upstream server using [Network Address Translation (NAT)](https://en.wikipedia.org/wiki/Network_address_translation) or forward inbound packets for Direct Server Return (DSR).

### Layer 7 load balancing

Layer 7 load balancers look at the [application layer](#communication) to decide how to distribute requests.  This can involve contents of the header, message, and cookies.  Layer 7 load balancers terminate network traffic, read the message, make a load-balancing decision, then open a connection to the selected server.  For example, a layer 7 load balancer can direct video traffic to servers that host videos while directing more sensitive user billing traffic to security-hardened servers.

At the cost of flexibility, layer 4 load balancing requires less time and computing resources than layer 7, although the performance impact can be minimal on modern commodity hardware.

### Consistent hashing

Consistent hashing distributes requests or keys across servers arranged on a logical **hash ring** so that adding or removing a node only remaps roughly `K / n` keys on average (where `K` is the number of keys and `n` is the number of nodes), minimizing cache invalidation and data movement.

* **Hash ring** - Both servers and request keys are hashed onto the same circular hash space (e.g., `0` to `2^32 - 1`).
* **Lookup** - A request is routed to the first server encountered moving clockwise from the key's hash position.
* **Virtual nodes (vnodes)** - Each physical server is mapped to multiple positions on the ring.  Without virtual nodes, uneven spacing can cause severe skew and hotspots; virtual nodes smooth load distribution and allow weighting nodes by capacity.

### Horizontal scaling

Load balancers can also help with horizontal scaling, improving performance and availability.  Scaling out using commodity machines is more cost-efficient and results in higher availability than scaling up a single server on more expensive hardware, called **Vertical Scaling**.  It is also easier to hire for talent working on commodity hardware than it is for specialized enterprise systems.

#### Disadvantage(s): horizontal scaling

* Scaling horizontally introduces complexity and involves cloning servers
    * Servers should ideally be stateless (no authoritative per-instance user state such as in-memory sessions); user data such as profiles or media should live in shared services (databases or object storage)
    * Sessions can be stored in a centralized data store such as a [database](#database) (SQL, NoSQL) or a shared in-memory [cache](#cache) (e.g., Redis, which offers optional persistence, or Memcached)—or carried in stateless signed tokens—to avoid stickiness; sticky sessions at the [load balancer](#load-balancer) risk lost sessions on node failure and uneven load skew
* Downstream servers such as caches and databases need to handle more simultaneous connections as upstream servers scale out (often requiring connection pooling or proxies)

### Disadvantage(s): load balancer

* The load balancer can become a performance bottleneck if it does not have enough resources or if it is not configured properly.
* Introducing a load balancer to help eliminate a single point of failure results in increased complexity.
* A single load balancer is a single point of failure; configuring multiple load balancers further increases complexity.

### Source(s) and further reading

* [NGINX architecture](https://blog.nginx.org/blog/inside-nginx-how-we-designed-for-performance-scale)
* [HAProxy architecture guide](https://github.com/haproxy/haproxy/blob/master/doc/intro.txt)
* [Scalability](https://lecloud.tumblr.com/post/7295452622/scalability-for-dummies-part-1-clones)
* [Wikipedia](https://en.wikipedia.org/wiki/Load_balancing_(computing))
* [Layer 4 load balancing](https://www.f5.com/glossary/layer-4-load-balancing)
* [Layer 7 load balancing](https://www.f5.com/glossary/layer-7-load-balancing)
* [Consistent hashing](https://en.wikipedia.org/wiki/Consistent_hashing)
* [ELB listener config](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-listeners.html)

## Reverse proxy (web server)

<p align="center">
  <img src="images/n41Azff.png" />
  <br/>
  <i><a href="https://upload.wikimedia.org/wikipedia/commons/6/67/Reverse_proxy_h2g2bob.svg">Source: Wikipedia</a></i>
</p>

A reverse proxy is a web server that centralizes internal services and provides unified interfaces to the public.  Requests from clients are forwarded to a server that can fulfill it before the reverse proxy returns the server's response to the client.

Additional benefits include:

* **Increased security** - Hide information about backend servers, blocklist IPs, limit number of connections per client
* **Increased scalability and flexibility** - Clients only see the reverse proxy's IP, allowing you to scale servers or change their configuration
* **TLS (SSL) termination** - Decrypt incoming requests and encrypt server responses so backend servers offload TLS handshakes
    * Centralizes [X.509 certificate](https://en.wikipedia.org/wiki/X.509) management on trusted private networks (zero-trust environments may re-encrypt or use mTLS to backends)
* **Compression** - Compress server responses (e.g., gzip, Brotli)
* **Caching** - Return the response for cached requests
* **Static content** - Serve static content directly
    * HTML/CSS/JS
    * Photos
    * Videos
    * Etc
* **API gateway capabilities** - Act as an [API gateway](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/gateway) handling request aggregation, authentication/authorization, rate limiting, API versioning, and protocol translation (e.g., REST/HTTP to gRPC)

### Load balancer vs reverse proxy

* Deploying a load balancer is useful when you have multiple servers.  Often, load balancers route traffic across a pool of servers serving the same function.
* Reverse proxies can be useful even with just one web server or application server, opening up the security, caching, compression, and routing benefits described above; an **API gateway** further specializes a layer 7 reverse proxy with API-level auth, rate limiting, and request composition.
* Solutions such as NGINX, HAProxy, and Envoy can support both layer 7 reverse proxying and load balancing.

### Disadvantage(s): reverse proxy

* Introducing a reverse proxy results in increased complexity and an extra network hop.
* A single reverse proxy is a single point of failure; configuring multiple reverse proxies (e.g., with [fail-over](https://en.wikipedia.org/wiki/Failover)) further increases complexity.

### Source(s) and further reading

* [Reverse proxy vs load balancer](https://www.f5.com/glossary/reverse-proxy-vs-load-balancer)
* [NGINX architecture](https://blog.nginx.org/blog/inside-nginx-how-we-designed-for-performance-scale)
* [HAProxy architecture guide](https://github.com/haproxy/haproxy/blob/master/doc/intro.txt)
* [Wikipedia](https://en.wikipedia.org/wiki/Reverse_proxy)
* [API gateways (Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/gateway)

## Application layer

<p align="center">
  <img src="images/yB5SYwm.png" />
  <br/>
  <i><a href="https://lethain.com/introduction-to-architecting-systems-for-scale/#platform_layer">Source: Intro to architecting systems for scale</a></i>
</p>

Separating out the web layer from the application layer (also known as platform layer) allows you to scale and configure both layers independently.  Adding a new API results in adding application servers without necessarily adding additional web servers.  The **single responsibility principle** advocates for small and autonomous services that work together.  Small teams with small services can plan more aggressively for rapid growth.

Workers in the application layer also help enable [asynchronism](#asynchronism).

### Microservices

Related to this discussion are [microservices](https://en.wikipedia.org/wiki/Microservices), which can be described as a suite of independently deployable, small, modular services.  Each service runs a unique process, owns its domain data, and communicates through a well-defined, lightweight mechanism (such as HTTP/REST, gRPC, or asynchronous events) to serve a business goal. <sup><a href="https://smartbear.com/learn/api-design/microservices">1</a></sup>

Pinterest, for example, could have the following microservices: user profile, follower, feed, search, photo upload, etc.

### Service discovery

Systems such as [Consul](https://developer.hashicorp.com/consul/docs), [etcd](https://etcd.io/docs/), and [Apache ZooKeeper](https://zookeeper.apache.org/doc/current/)—as well as orchestrator-native mechanisms such as [Kubernetes Services](https://kubernetes.io/docs/concepts/services-networking/service/) and CoreDNS—help services find dynamic instances by tracking registered names, addresses, and ports.  Discovery can be **client-side** (clients query the registry and load-balance directly) or **server-side** (clients send traffic through a load balancer, DNS virtual IP, or service-mesh sidecar such as Envoy).  [Health checks](https://developer.hashicorp.com/consul/docs/register/health-check/vm) verify instance readiness/liveness (often via an [HTTP](#hypertext-transfer-protocol-http) or gRPC endpoint), and registries such as Consul, etcd, and ZooKeeper also provide strongly consistent [key-value](#key-value-store) / coordination storage for shared configuration.

### Architecture patterns

When designing distributed systems, common architectural patterns help satisfy reliability, scalability, and operational constraints. Microsoft's [Cloud Design Patterns (Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/patterns/) is a comprehensive catalog covering each pattern's context, trade-offs, and implementation guidance.

### Disadvantage(s): application layer

* Adding an application layer with loosely coupled services requires mature CI/CD, observability (centralized logging, metrics, and distributed tracing), and clear team boundaries compared to a modular monolith.
* **Distributed data management** - Isolating data per microservice eliminates cross-service ACID joins and transactions, requiring eventual consistency, Sagas, [idempotent operations](#idempotent-operations), and the [transactional outbox pattern](#transactional-outbox-pattern).
* **Network overhead and partial failures** - In-process calls become network RPCs subject to serialization latency, timeouts, and cascading retry storms, requiring bounded retries with jitter, circuit breakers, and bulkheads.

### Source(s) and further reading

* [Intro to architecting systems for scale](https://lethain.com/introduction-to-architecting-systems-for-scale/)
* [Crack the system design interview](https://puncsky.github.io/blog/2016/02/14/crack-the-system-design-interview/)
* [Service oriented architecture](https://en.wikipedia.org/wiki/Service-oriented_architecture)
* [Introduction to ZooKeeper](https://www.slideshare.net/slideshow/introduction-to-apache-zookeeper/16567274)
* [Here's what you need to know about building microservices](https://cloudncode.blog/2016/07/22/msa-getting-started/)

## Database

<p align="center">
  <img src="images/Xkm5CXz.png" />
  <br/>
  <i><a href="https://www.youtube.com/watch?v=kKjm4ehYiMs">Source: Scaling up to your first 10 million users</a></i>
</p>

### Relational database management system (RDBMS)

A relational database (such as PostgreSQL or MySQL) organizes data into tables (relations) of rows and columns with enforced schemas, queried using **SQL**.

**ACID** is a set of properties of relational database [transactions](https://en.wikipedia.org/wiki/Database_transaction).

* **Atomicity** - Each transaction is all or nothing
* **Consistency** - Any transaction preserves database invariants and constraints, bringing the database from one valid state to another (distinct from CAP linearizability)
* **Isolation** - Controls how concurrent transactions observe each other's changes (full serializability matches serial execution; many databases default to weaker levels such as Read Committed or Repeatable Read)
* **Durability** - Once a transaction has been committed, it remains committed even after a crash or power loss (typically via a write-ahead log on non-volatile storage)

There are many techniques to scale a relational database: **leader-follower replication**, **leader-leader replication**, **federation**, **sharding**, **denormalization**, and **SQL tuning**.

<a id="master-slave-replication"></a>

#### Leader-follower replication

The leader (also called primary, or traditionally `master` in older diagrams) serves reads and writes, replicating writes to one or more followers (read replicas, or `slaves`), which serve only reads.  Followers can also replicate to additional followers in a tree-like (cascading) fashion.  If the leader goes offline, the system can continue to operate in read-only mode until a follower is promoted to a leader or a new leader is provisioned.

* **Asynchronous replication** - The leader commits locally and returns immediately before followers apply the write, minimizing write latency at the risk of stale follower reads and data loss if the leader fails before replicating.
* **Synchronous / semi-synchronous replication** - The leader waits for all (synchronous) or at least one / a quorum of followers (semi-synchronous) to persist the write before acknowledging commit, preventing committed data loss (`RPO = 0`) at the cost of higher write latency and reduced write availability if required replicas are unreachable.

<p align="center">
  <img src="images/C9ioGtn.png" />
  <br/>
  <i><a href="https://speakerdeck.com/jboner/scalability-availability-and-stability-patterns/">Source: Scalability, availability, stability, patterns</a></i>
</p>

##### Disadvantage(s): leader-follower replication

* Additional fail-over and fencing logic is needed to promote a follower to a leader without split-brain.
* Clients reading from asynchronous followers can observe stale data (mitigated by routing read-your-writes queries to the leader or tracking replication log positions).
* See [Disadvantage(s): replication](#disadvantages-replication) for points related to **both** leader-follower and leader-leader.

<a id="master-master-replication"></a>

#### Leader-leader replication

In leader-leader (multi-leader, active-active, or `master-master`) replication, multiple leaders serve both reads and writes and coordinate with each other on writes.  If one leader goes down, the system can continue to operate with both reads and writes.

<p align="center">
  <img src="images/krAHLGg.png" />
  <br/>
  <i><a href="https://speakerdeck.com/jboner/scalability-availability-and-stability-patterns/">Source: Scalability, availability, stability, patterns</a></i>
</p>

##### Disadvantage(s): leader-leader replication

* You'll need a load balancer or you'll need to make changes to your application logic to determine where to write.
* Most leader-leader systems are either loosely consistent (violating single-copy ACID guarantees across nodes) or incur high write latency due to cross-leader synchronization.
* Concurrent writes to the same record require explicit conflict resolution (e.g., last-write-wins timestamps which can silently drop updates, CRDTs, or custom application merge logic), which grows harder as write nodes and network latency increase.
* See [Disadvantage(s): replication](#disadvantages-replication) for points related to **both** leader-follower and leader-leader.

##### Disadvantage(s): replication

* With asynchronous replication, newly committed writes can be lost if the leader fails before replicating them to other nodes.
* Every write is replayed on every read replica: replication scales read capacity, not write capacity, and write-heavy workloads leave fewer replica I/O and CPU resources for serving reads.
* Direct fan-out to many read replicas increases network and CPU load on the leader, leading to greater replication lag unless cascading (tree) replication is used.
* Replicas can lag behind parallel leader writes if single-threaded or poorly tuned log replay is used (modern engines such as MySQL 8.0+ and PostgreSQL support parallel/multi-worker replay).
* Replication adds more hardware and operational complexity.

##### Source(s) and further reading: replication

* [Scalability, availability, stability, patterns](https://speakerdeck.com/jboner/scalability-availability-and-stability-patterns/)
* [Multi-leader replication](https://en.wikipedia.org/wiki/Multi-master_replication)

#### Federation

<p align="center">
  <img src="images/U3qV33e.png" />
  <br/>
  <i><a href="https://www.youtube.com/watch?v=kKjm4ehYiMs">Source: Scaling up to your first 10 million users</a></i>
</p>

Federation (or functional partitioning) splits up databases by function.  For example, instead of a single, monolithic database, you could have three databases: **forums**, **users**, and **products**, resulting in less read and write traffic to each database and therefore less replication lag.  Smaller databases result in more data that can fit in memory, which in turn results in more cache hits due to improved cache locality.  With no single central leader handling writes across all functional domains, write load scales independently across databases, increasing overall throughput.

##### Disadvantage(s): federation

* Federation is not effective if your schema is dominated by a few huge tables within a single domain (requiring [sharding](#sharding) instead).
* You'll need to update your application logic to determine which database to read and write.
* Joining data from two databases is more complex and typically handled in the application layer or via a [server link](https://stackoverflow.com/questions/5145637/querying-data-by-joining-two-tables-in-two-database-on-different-servers) / foreign data wrapper.
* Single-database ACID transactions and foreign-key constraints no longer span across federated databases, requiring distributed coordination (e.g., sagas or two-phase commit).
* Federation adds more hardware and operational complexity.

##### Source(s) and further reading: federation

* [Scaling up to your first 10 million users](https://www.youtube.com/watch?v=kKjm4ehYiMs)

#### Sharding

<p align="center">
  <img src="images/wU8x5Id.png" />
  <br/>
  <i><a href="https://speakerdeck.com/jboner/scalability-availability-and-stability-patterns/">Source: Scalability, availability, stability, patterns</a></i>
</p>

Sharding (horizontal partitioning across nodes) distributes rows of the same logical table across multiple databases such that each shard manages only a subset of the data.  Taking a `users` database as an example, as the number of users increases, more shards are added to the cluster.

Similar to the advantages of [federation](#federation), sharding reduces read and write traffic per shard, reduces index size per shard, and improves buffer-pool cache hit rates.  If one shard goes down, the remaining shards stay operational (blast-radius isolation), though each shard still needs replication to avoid data loss and downtime.  With no single central leader handling all writes, writes scale horizontally across shards.

Common sharding strategies:

* **Hash-based sharding** (e.g., `hash(user_id) % N` or [consistent hashing](#consistent-hashing) on a high-cardinality key) - Distributes writes evenly to prevent hotspots, at the cost of scatter-gather range queries across shards.
* **Range-based sharding** (e.g., key or time ranges with dynamic splitting) - Enables efficient range scans on the shard key, at the risk of write hotspots (e.g., monotonic timestamps hitting the latest shard, or skewed ranges such as name prefixes).
* **Directory or geography-based sharding** (lookup table or region/tenant ID) - Supports data residency and custom tenant placement, at the cost of lookup-service dependency or uneven shard sizes.

##### Disadvantage(s): sharding

* Application logic must route queries by shard key, or rely on sharding middleware / distributed SQL proxies (e.g., Vitess for MySQL, Citus for PostgreSQL).
* Data or traffic distribution can become skewed (hot shards / hot keys)—for example, a celebrity user or large tenant overloading one shard (mitigated via caching or compound/salted shard keys).
    * Resharding and rebalancing data without downtime adds complexity; a sharding function based on [consistent hashing](#consistent-hashing) or virtual shards minimizes transferred data.
* Queries that do not filter by the shard key require expensive **scatter-gather** fan-out across all shards, and cross-shard joins and multi-shard ACID transactions (requiring two-phase commit or sagas) are slow and complex.
* Sharding adds more hardware and operational complexity.

##### Source(s) and further reading: sharding

* [The coming of the shard](https://highscalability.com/an-unorthodox-approach-to-database-design-the-coming-of-the/)
* [Shard database architecture](https://en.wikipedia.org/wiki/Shard_(database_architecture))
* [Consistent hashing](https://www.paperplanes.de/2011/12/9/the-magic-of-consistent-hashing.html)

#### Denormalization

Denormalization improves read performance at the expense of write performance and storage by duplicating pre-joined or pre-computed data across tables to avoid expensive joins.  Some RDBMSs such as [PostgreSQL](https://www.postgresql.org/docs/current/rules-materializedviews.html) and Oracle support [materialized views](https://en.wikipedia.org/wiki/Materialized_view) to persist pre-computed query results on disk; note that native PostgreSQL materialized views require explicit refreshes (`REFRESH MATERIALIZED VIEW`), whereas systems like Oracle support incremental on-commit refresh for eligible queries.

Once data becomes distributed across separate database instances or shards with [federation](#federation) and [sharding](#sharding), joins across network boundaries become expensive and complex.  Denormalization often circumvents the need for distributed joins.

In many read-heavy systems, reads outnumber writes 100:1 or 1000:1.  A read requiring a complex multi-table join can be expensive, especially when working sets exceed memory and incur random disk I/O.

##### Disadvantage(s): denormalization

* Data is duplicated, increasing storage usage.
* Keeping redundant copies consistent requires application dual-writes, database triggers, change data capture (CDC), or periodic materialized-view refreshes, risking update anomalies or stale reads.
* A denormalized schema under heavy write load can perform worse than its normalized counterpart due to write amplification across duplicated copies.

##### Source(s) and further reading: denormalization

* [Denormalization](https://en.wikipedia.org/wiki/Denormalization)
* [PostgreSQL Materialized Views](https://www.postgresql.org/docs/current/rules-materializedviews.html)

#### SQL tuning

SQL tuning is a broad topic and many [books](https://www.amazon.com/s?k=sql+tuning) have been written as reference.

It's important to **benchmark** and **profile** to simulate and uncover bottlenecks.

* **Benchmark** - Simulate high-load database and HTTP workloads with tools such as `sysbench`, `pgbench`, or [ab](https://httpd.apache.org/docs/current/programs/ab.html).
* **Profile** - Enable tools such as the [slow query log](https://dev.mysql.com/doc/refman/8.4/en/slow-query-log.html) or `pg_stat_statements`, and inspect execution plans with [`EXPLAIN` / `EXPLAIN ANALYZE`](https://www.postgresql.org/docs/current/using-explain.html) to identify full table scans, bad join orders, and row-estimate mismatches.

Benchmarking and profiling might point you to the following optimizations.

##### Tighten up the schema

* Relational storage engines (e.g., InnoDB, PostgreSQL) read and write fixed-size disk pages (typically 8–16 KiB); using compact data types fits more rows and index entries per page, improving buffer-pool cache efficiency.
* Use `TEXT` for large variable-length strings such as blog posts (modern engines store small `TEXT`/`VARCHAR` values inline on the data page and overflow large values off-page via pointers).  For keyword or boolean text search, use a dedicated `FULLTEXT` / `GIN` (`tsvector`) index or external search engine rather than `LIKE '%term%'`.
* Use `INT` for signed integers up to `2^31 - 1` (~2.15 billion) or `INT UNSIGNED` up to `2^32 - 1` (~4.29 billion) where supported, and use `BIGINT` (64-bit) for high-growth primary keys to avoid ID exhaustion.
* Use `DECIMAL` (or integer minor units such as cents) for currency to avoid floating-point representation errors.
* Avoid storing large `BLOB`s in the database; store files in object storage (e.g., S3) and persist only the URI/key and metadata.
* In MySQL, `VARCHAR` length prefixes take 1 byte for values up to 255 **bytes** (not characters under multi-byte encodings like `utf8mb4`, where 255 characters can require up to 1,020 bytes and a 2-byte prefix).
* Set the `NOT NULL` constraint where applicable to enforce data integrity and [reduce null-bitmap / index overhead](https://stackoverflow.com/questions/1017239/how-do-null-values-affect-performance-in-a-database-search).

##### Use good indices

* Columns used in `WHERE` filters, `JOIN` conditions, `ORDER BY`, and `GROUP BY` are prime candidates for indices; adding projected `SELECT` columns creates a **covering index** (index-only scan) that avoids fetching the base table row.
* In **composite (multi-column) indices**, column order matters (**leftmost-prefix rule**): an index on `(user_id, created_at)` accelerates queries filtering on `user_id` or `(user_id, created_at)`, not `created_at` alone.
* Compare the two dominant on-disk index/storage structures:
    * **[B+ trees](https://en.wikipedia.org/wiki/B%2B_tree)** (default in PostgreSQL, MySQL InnoDB, Oracle) - Self-balancing page trees that keep keys sorted in linked leaf pages for `O(log N)` point lookups and fast range scans; updates modify pages in place (backed by a WAL), trading higher random write I/O for predictable read latency.
    * **[LSM-trees (Log-Structured Merge-trees)](https://en.wikipedia.org/wiki/Log-structured_merge-tree)** (RocksDB, Cassandra, Bigtable, HBase) - Buffer writes in an in-memory sorted **MemTable** (plus append-only WAL) and flush immutable sorted **SSTables** sequentially to disk, merging them via background **compaction**; deliver high write throughput via sequential I/O, at the cost of compaction overhead and checking multiple SSTables on reads (mitigated by **Bloom filters**).
* Indices are persisted on disk and cached in RAM (buffer pool): over-indexing requires additional disk and memory space and slows down writes (`INSERT`, `UPDATE`, `DELETE`) because every affected index must be updated.
* When bulk-loading large datasets, dropping or disabling non-unique secondary indices before loading and rebuilding them afterward is often significantly faster.

##### Avoid expensive joins

* [Denormalize](#denormalization) where read latency demands it, and avoid correlated subqueries or N+1 query loops in application code.

##### Partition tables

* **Declarative horizontal partitioning** (`PARTITION BY RANGE / LIST / HASH` on a single server, e.g., [partitioning](https://www.postgresql.org/docs/current/ddl-partitioning.html) an events table by month) keeps active partition indices small enough to fit in memory, enables **partition pruning**, and allows fast retention drops (`DROP PARTITION` instead of expensive bulk `DELETE`s).
* **Vertical partitioning** splits wide or infrequently accessed cold columns into a separate table so hot columns stay compact in the buffer pool.

<a id="tune-the-query-cache"></a>

##### Avoid database query-cache contention

* In MySQL 5.7 and earlier, the built-in [query cache](https://dev.mysql.com/doc/refman/5.7/en/query-cache.html) suffered from coarse table-level invalidation mutex contention under write load ([performance issues](https://www.percona.com/blog/mysql-5-7-performance-tuning-immediately-after-installation/)); it was deprecated in MySQL 5.7.20 and removed in MySQL 8.0 in favor of InnoDB buffer-pool tuning and external [application caching](#application-caching).

##### Source(s) and further reading: SQL tuning

* [Use The Index, Luke! — A Guide to Database Performance for Developers](https://use-the-index-luke.com/)
* [PostgreSQL: Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html)
* [PostgreSQL: Table Partitioning](https://www.postgresql.org/docs/current/ddl-partitioning.html)
* [B+ tree](https://en.wikipedia.org/wiki/B%2B_tree) and [Log-structured merge-tree (LSM-tree)](https://en.wikipedia.org/wiki/Log-structured_merge-tree)
* [RocksDB Overview](https://github.com/meta/rocksdb/wiki/RocksDB-Overview)
* [Tips for optimizing MySQL queries](https://web.archive.org/web/20180818155555/http://aiddroid.com/10-tips-optimizing-mysql-queries-dont-suck/)
* [Is there a good reason I see VARCHAR(255) used so often?](https://stackoverflow.com/questions/1217466/is-there-a-good-reason-i-see-varchar255-used-so-often-as-opposed-to-another-l)
* [How do null values affect performance?](https://stackoverflow.com/questions/1017239/how-do-null-values-affect-performance-in-a-database-search)
* [Slow query log](https://dev.mysql.com/doc/refman/8.4/en/slow-query-log.html)

### NoSQL

NoSQL encompasses non-relational data stores organized as a **key-value store**, **document store**, **wide column store**, or **graph database**.  Data is typically denormalized around access patterns, and joins are generally performed in application code.  Many early NoSQL stores traded multi-record ACID transactions for horizontal scalability and [eventual consistency](#eventual-consistency), though several modern NoSQL stores (e.g., MongoDB 4+, DynamoDB Transactions, FoundationDB) support multi-item ACID transactions, while [Distributed SQL / NewSQL](#sql-or-nosql) databases (e.g., Spanner, CockroachDB) provide horizontal sharding with full relational SQL and ACID.

**BASE** is often used to describe the properties of AP-oriented NoSQL databases as an alternative to strict [ACID](#relational-database-management-system-rdbms) transactions.  Under the [CAP theorem](#cap-theorem), BASE systems favor availability over strong consistency during network partitions.

* **Basically available** - The system remains available to serve requests (per CAP, potentially returning stale data or partial responses rather than blocking for global consistency).
* **Soft state** - Replica state may change over time even without new client writes (due to asynchronous replication, background anti-entropy reconciliation, or TTL expiration).
* **Eventual consistency** - If no new updates are made to a given data item, all replicas eventually converge to the same value.

In addition to choosing between [SQL or NoSQL](#sql-or-nosql), it is helpful to understand which type of NoSQL database best fits your use case(s).  We'll review **key-value stores**, **document stores**, **wide column stores**, and **graph databases** in the next section.

#### Key-value store

> Abstraction: hash table (point lookups) or ordered map (range scans)

Hash-indexed key-value stores (e.g., Memcached, Redis) generally provide amortized `O(1)` point reads and writes in memory or on SSD, while ordered key-value engines backed by LSM-trees or B+ trees (e.g., RocksDB, etcd, TiKV) maintain keys in [lexicographic order](https://en.wikipedia.org/wiki/Lexicographical_order), trading `O(1)` lookups for `O(log N)` access with efficient key-range scans.  Key-value stores can also associate metadata (such as TTL or version numbers) with a value.

Key-value stores provide high throughput and low latency for simple primary-key access patterns or rapidly changing state (such as caching, session stores, and rate-limiting counters).  Because values are opaque to pure key-value engines (no secondary queries or joins unless built manually), complex query logic shifts to the application layer.

Ordered key-value engines frequently serve as the storage layer underneath document stores, wide-column stores, graph databases, and distributed SQL systems.

##### Source(s) and further reading: key-value store

* [Key-value database](https://en.wikipedia.org/wiki/Key-value_database)
* [Disadvantages of key-value stores](https://stackoverflow.com/questions/4056093/what-are-the-disadvantages-of-using-a-key-value-table-over-nullable-columns-or)
* [Redis architecture](https://architecturenotes.co/p/redis)
* [Redis internals](https://redis.io/docs/latest/operate/oss_and_stack/reference/internals/)
* [Memcached architecture](https://docs.memcached.org/)

#### Document store

> Abstraction: key-value store with documents stored as values

A document store is centered around documents (XML, JSON, BSON, etc.), where a document stores all information for a given object.  Document stores provide APIs or a query language to query based on the internal structure of the document itself.  *Note, many key-value stores include features for working with a value's metadata, blurring the lines between these two storage types.*

Based on the underlying implementation, documents are organized by collections, tags, metadata, or directories.  Although documents can be organized or grouped together, documents may have fields that are completely different from each other.

Document stores like [MongoDB](https://www.mongodb.com/resources/products/fundamentals/mongodb-architecture) and [CouchDB](https://blog.couchdb.org/2016/08/01/couchdb-2-0-architecture/) provide expressive JSON query APIs, secondary indices on nested fields, and aggregation pipelines, while engines such as Couchbase (SQL++) and [AWS DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html) (PartiQL) also offer SQL-compatible query syntax.

*Note on **Amazon Dynamo (2007)** vs. **AWS DynamoDB (2012+)**:* Amazon's 2007 [Dynamo paper](https://www.read.seas.harvard.edu/~kohler/class/cs239-w08/decandia07dynamo.pdf) described an internal leaderless, eventually consistent (AP), opaque **key-value** store using consistent hashing, sloppy quorums, hinted handoff, and vector clocks (inspiring Riak, Voldemort, and Cassandra's replication ring).  Managed [AWS DynamoDB](https://www.usenix.org/conference/atc22/presentation/elhemali) supports both **key-value and document** data models (partition key + optional sort key, nested JSON attributes, local/global secondary indices, and ACID transactions) and uses leader-based Paxos replication per storage partition with optional strongly consistent reads.

Document stores excel when an entity's data is read and written together as a self-contained aggregate with evolving or polymorphic attributes (e.g., product catalogs, user profiles, content management).  They are a weaker fit for highly normalized many-to-many relationships or frequent cross-document updates and joins (where relational databases—including PostgreSQL `JSONB` for hybrid workloads—are often simpler).

##### Source(s) and further reading: document store

* [Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database)
* [MongoDB architecture](https://www.mongodb.com/resources/products/fundamentals/mongodb-architecture)
* [CouchDB architecture](https://blog.couchdb.org/2016/08/01/couchdb-2-0-architecture/)
* [Amazon DynamoDB (USENIX ATC '22 paper)](https://www.usenix.org/conference/atc22/presentation/elhemali) and [Dynamo: Amazon's Highly Available Key-value Store (SOSP '07)](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf)
* [Elasticsearch architecture](https://www.elastic.co/blog/found-elasticsearch-from-the-bottom-up)

#### Wide column store

<p align="center">
  <img src="images/n16iOGk.png" />
  <br/>
  <i><a href="https://blog.grio.com/2015/11/sql-nosql-a-brief-history.html">Source: SQL &amp; NoSQL, a brief history</a></i>
</p>

> Abstraction: sparse multi-dimensional sorted map `(RowKey, ColumnFamily:ColumnQualifier, Timestamp) -> Value` (Bigtable/HBase) or partitioned wide rows `(PartitionKey, ClusteringColumns...) -> Columns` (Cassandra/ScyllaDB)

In a wide-column store, rows are identified by a primary key and can contain flexible, sparse columns written with per-cell timestamps for versioning or conflict resolution:

* **Bigtable / HBase model** - A table defines a small fixed set of **column families** (stored together on disk in LSM-tree SSTables/HFiles for access locality), while each row can dynamically use arbitrary **column qualifiers** within a family.
* **Cassandra / ScyllaDB model (CQL)** - Tables use a composite primary key consisting of a **partition key** (hashed to place the partition on nodes around the ring) and optional **clustering columns** (physically sorting rows *within* that partition for fast range queries).  *(Note: the diagram above illustrates early Cassandra's pre-CQL3 Thrift "super column" model, deprecated in 2013 and replaced by composite `(partition_key, clustering_columns)` primary keys.)*

Google introduced [Bigtable](https://www.read.seas.harvard.edu/~kohler/class/cs239-w08/chang06bigtable.pdf) as the first wide-column store, influencing open-source [HBase](https://hbase.apache.org/book.html) (often used in the Hadoop ecosystem) and [Cassandra](https://cassandra.apache.org/doc/latest/cassandra/architecture/overview.html) (originally developed at Facebook).  **Key ordering and consistency differ significantly across implementations:**

* **Bigtable and HBase** partition tables by **row-key ranges** (tablets/regions) in global lexicographic byte order with single-server region ownership, providing strong single-row consistency (**CP**) and efficient cross-row range scans (at the risk of hotspots on monotonic row keys).
* **Cassandra** hashes **partition keys** across a leaderless consistent-hashing ring (`Murmur3Partitioner`)—so partition keys are **not** ordered lexicographically across the cluster—while maintaining **clustering columns** in sorted order *within* each partition.  It offers tunable replication consistency (`ONE`, `QUORUM`, `LOCAL_QUORUM`, `ALL`), typically favoring high availability (**AP**) with last-write-wins timestamps.

Backed by [LSM-trees](#use-good-indices) and immutable SSTables, wide-column stores excel at massive write throughput, predictable partition-key + clustering-range queries, and multi-terabyte to petabyte time-series, messaging, or event datasets, while ad-hoc queries and secondary joins outside the primary key path are expensive (schemas must be designed around queries).

Note that wide-column stores are different from analytical [column-oriented DBMSs](https://en.wikipedia.org/wiki/Column-oriented_DBMS) (e.g., ClickHouse, BigQuery, Redshift, Snowflake), which store each column contiguously across rows for OLAP aggregations and scans.

##### Source(s) and further reading: wide column store

* [SQL & NoSQL, a brief history](https://blog.grio.com/2015/11/sql-nosql-a-brief-history.html)
* [Bigtable: A Distributed Storage System for Structured Data (OSDI '06)](https://static.googleusercontent.com/media/research.google.com/en//archive/bigtable-osdi06.pdf)
* [Apache HBase Reference Guide](https://hbase.apache.org/book.html)
* [Apache Cassandra Architecture Overview](https://cassandra.apache.org/doc/latest/cassandra/architecture/overview.html)

#### Graph database

<p align="center">
  <img src="images/fNcl65g.png" />
  <br/>
  <i><a href="https://en.wikipedia.org/wiki/File:GraphDatabase_PropertyGraph.png">Source: Graph database</a></i>
</p>

> Abstraction: graph

In a graph database, entities are stored as **nodes** (vertices) and relationships are stored directly as **edges** (either as labeled **property graphs** or **RDF** subject-predicate-object triples), eliminating relational join tables and foreign-key lookups.  Native graph engines use **index-free adjacency** (nodes maintain direct physical references to adjacent edges), making multi-hop local traversals (e.g., 3+ degree connections, fraud rings, dependency or knowledge graphs, recommendations) proportional to the traversed subgraph rather than total table size.

Modern graph databases are queried via declarative languages such as **Cypher**, **ISO GQL**, **Apache TinkerPop Gremlin**, or **SPARQL** over binary or HTTP protocols (e.g., Bolt, [gRPC](#remote-procedure-call-rpc), GraphQL, and [REST APIs](#representational-state-transfer-rest)).

##### Disadvantage(s): graph database

* **Horizontal sharding is difficult** - Partitioning a highly connected graph across nodes without cutting edges is NP-hard; cross-shard traversals incur network round-trips, and high-degree **supernodes** (e.g., celebrity accounts with millions of edges) create fan-out bottlenecks (which is why hyperscale social feeds often store adjacency lists in sharded SQL/KV stores plus graph caches such as Meta's TAO).
* Less suited than relational, wide-column, or columnar stores for simple key-value CRUD or full-dataset analytical scans.

##### Source(s) and further reading: graph

* [Graph database](https://en.wikipedia.org/wiki/Graph_database)
* [Neo4j Graph Database Concepts](https://neo4j.com/docs/getting-started/graph-database/)
* [Apache TinkerPop (Gremlin)](https://tinkerpop.apache.org/)
* [FlockDB](https://github.com/twitter-archive/flockdb)
* [Dgraph](https://docs.dgraph.io/)

#### Source(s) and further reading: NoSQL

* [Explanation of base terminology](https://stackoverflow.com/questions/3342497/explanation-of-base-terminology)
* [NoSQL databases a survey and decision guidance](https://medium.com/baqend-blog/nosql-databases-a-survey-and-decision-guidance-ea7823a822d#.wskogqenq)
* [Scalability](https://lecloud.tumblr.com/post/7994751381/scalability-for-dummies-part-2-database)
* [Introduction to NoSQL](https://www.youtube.com/watch?v=qI_g07C_Q5I)
* [NoSQL patterns](https://horicky.blogspot.com/2009/11/nosql-patterns.html)

### SQL or NoSQL

<p align="center">
  <img src="images/wXGqG5f.png" />
  <br/>
  <i><a href="https://www.infoq.com/articles/Transition-RDBMS-NoSQL/">Source: Transitioning from RDBMS to NoSQL</a></i>
</p>

Reasons for **SQL (RDBMS)**:

* Structured relational data with enforced schemas and foreign-key referential integrity
* Complex multi-table joins, aggregations, and ad-hoc secondary-index queries
* Strong multi-row [ACID](#relational-database-management-system-rdbms) transactions as a first-class default
* Mature ecosystem, tooling, operational patterns, and hybrid semi-structured support (e.g., PostgreSQL `JSONB` with GIN indices)
* Well-understood vertical scaling and read-replica patterns (though horizontal write sharding requires explicit partitioning or middleware such as Vitess/Citus)

Reasons for **NoSQL**:

* Semi-structured, nested, or rapidly evolving polymorphic schemas
* Access patterns are known upfront and centered on key/aggregate lookups without complex joins
* Built-in horizontal write partitioning (auto-sharding) across commodity nodes for multi-TB to PB scale
* Very high write ingestion throughput (e.g., LSM-tree wide-column stores) or sub-millisecond in-memory operations (key-value stores)

Sample workloads well-suited for NoSQL:

* Rapid ingest of clickstream, IoT, messaging, and time-series event logs (wide-column stores such as Cassandra, Bigtable, ScyllaDB)
* Real-time leaderboards, rate-limiting counters, sessions, and temporary shopping carts (in-memory key-value stores such as Redis)
* Product catalogs, user profiles, or CMS documents with varying nested attributes (document stores such as MongoDB, DynamoDB)
* Deep multi-hop relationship traversals such as fraud detection or knowledge graphs (graph databases such as Neo4j)

Reasons for **Distributed SQL / NewSQL** (e.g., [Google Cloud Spanner](https://static.googleusercontent.com/media/research.google.com/en//archive/spanner-osdi2012.pdf), [CockroachDB](https://docs.cockroachlabs.com/docs/stable/architecture/overview), TiDB, YugabyteDB):

* Need **both** horizontal auto-sharding / multi-zone fault tolerance (via Raft or Paxos consensus per range/tablet) **and** relational SQL schemas, secondary indices, joins, and distributed ACID transactions
* **Trade-off** - Higher write latency than single-node RDBMS or AP NoSQL due to consensus round-trips and distributed transaction coordination (2PC + synchronized clocks such as TrueTime or Hybrid Logical Clocks), plus higher operational/infrastructure cost

In practice, large systems often use **polyglot persistence**: a relational or Distributed SQL database as the transactional system of record, paired with specialized stores (e.g., Redis for caching/counters, OpenSearch/Elasticsearch for full-text search, wide-column or object storage for high-volume events and blobs).

#### Source(s) and further reading: SQL or NoSQL

* [Scaling up to your first 10 million users](https://www.youtube.com/watch?v=kKjm4ehYiMs)
* [SQL vs NoSQL differences](https://www.sitepoint.com/sql-vs-nosql-differences/)
* [SQL vs. NoSQL Databases: What's the Difference? (IBM)](https://www.ibm.com/think/topics/sql-vs-nosql)
* [Spanner: Google's Globally-Distributed Database (OSDI '12)](https://static.googleusercontent.com/media/research.google.com/en//archive/spanner-osdi2012.pdf)
* [CockroachDB Architecture Overview](https://docs.cockroachlabs.com/docs/stable/architecture/overview)

## Cache

<p align="center">
  <img src="images/Q6z24La.png" />
  <br/>
  <i><a href="https://horicky.blogspot.com/2010/10/scalable-system-design-patterns.html">Source: Scalable system design patterns</a></i>
</p>

Caching improves page load times and can reduce the load on your servers and databases.  In this model, the dispatcher will first lookup if the request has been made before and try to find the previous result to return, in order to save the actual execution.

Databases often benefit from a uniform distribution of reads and writes across its partitions.  Popular items can skew the distribution, causing bottlenecks.  Putting a cache in front of a database can help absorb uneven loads and spikes in traffic.

### Client caching

Caches can be located on the client side (OS, browser, or mobile app), [server side](#reverse-proxy-web-server), or in a distinct cache layer.  [HTTP client caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching) uses headers such as `Cache-Control` (`max-age`, `immutable`) to satisfy repeat reads locally with zero network round trips, and `ETag` / `If-None-Match` for lightweight `304 Not Modified` revalidation—trading minimum latency against the inability to forcibly purge client-cached assets before expiry without versioned or content-hashed URLs.

### CDN caching

[CDNs](#content-delivery-network) are considered a type of cache.

### Web server caching

[Reverse proxies](#reverse-proxy-web-server) and caches such as [Varnish](https://www.varnish.org/) can serve static and dynamic content directly.  Web servers can also cache requests, returning responses without having to contact application servers.

### Database caching

Your database usually includes some level of caching in a default configuration, optimized for a generic use case.  Tweaking these settings for specific usage patterns can further boost performance.

### Application caching

In-memory caches such as [Memcached](https://memcached.org/) and [Redis](https://redis.io/) (or its open-source fork [Valkey](https://valkey.io/)) are key-value stores between your application and your data storage.  Since the data is held in RAM, it is much faster than typical databases where data is stored on disk.  RAM is more limited than disk, so [cache eviction](https://en.wikipedia.org/wiki/Cache_replacement_policies) algorithms decide which entries to drop when memory fills up:

* **[Least recently used (LRU)](https://en.wikipedia.org/wiki/Cache_replacement_policies#Least_recently_used_(LRU))** - Evicts entries that have not been accessed recently; simple and effective for temporal locality, but vulnerable to large one-off scans flushing hot keys.
* **[Least frequently used (LFU)](https://en.wikipedia.org/wiki/Cache_replacement_policies#Least_frequently_used_(LFU))** - Evicts entries with the lowest access frequency (often with time decay/aging, as in [Redis LFU](https://redis.io/docs/latest/develop/reference/eviction/) or `W-TinyLFU`), protecting hot keys under scan workloads.

Redis (and Valkey) offer features beyond Memcached's volatile key-value model:

* Optional persistence (RDB snapshots and AOF append-only logs)
* Built-in data structures such as sorted sets, hashes, lists, Streams, and HyperLogLog
* Native leader-follower replication, automatic fail-over (Sentinel), sharded Cluster mode, and atomic Lua scripting

Memcached remains attractive for pure, large-scale volatile caching of uniform objects due to its simple multi-threaded architecture, slab allocator (low per-key metadata overhead and minimal memory fragmentation), and straightforward client-side horizontal sharding.

There are multiple levels you can cache that fall into two general categories: **database queries** and **objects**:

* Row level
* Query-level
* Fully-formed serializable objects
* Fully-rendered HTML

Generally, you should try to avoid file-based caching, as it makes cloning and auto-scaling more difficult.

### Caching at the database query level

Whenever you query the database, hash the query as a key and store the result to the cache.  This approach suffers from invalidation issues:

* Hard to delete a cached result with complex queries
* If one piece of data changes such as a table cell, you need to delete all cached queries that might include the changed cell

### Caching at the object level

See your data as an object, similar to what you do with your application code.  Have your application assemble the dataset from the database into a class instance or a data structure(s):

* Remove the object from cache if its underlying data has changed
* Allows for asynchronous processing: workers assemble objects by consuming the latest cached object

Suggestions of what to cache:

* User sessions
* Fully rendered web pages
* Activity streams
* User graph data

### When to update the cache

Since you can only store a limited amount of data in cache, you'll need to determine which cache update strategy works best for your use case.

#### Cache-aside

<p align="center">
  <img src="images/ONjORqk.png" />
  <br/>
  <i><a href="https://www.slideshare.net/slideshow/from-cache-to-in-memory-data-grid-introduction-to-hazelcast/34802471">Source: From cache to in-memory data grid</a></i>
</p>

The application is responsible for reading and writing from storage.  The cache does not interact with storage directly.  On a read, the application does the following:

* Look for entry in cache, resulting in a cache miss
* Load entry from the database
* Add entry to cache
* Return entry

```python
def get_user(user_id):
    key = "user.{0}".format(user_id)
    cached = cache.get(key)
    if cached is not None:
        return json.loads(cached)
    user = db.query("SELECT * FROM users WHERE user_id = %s", (user_id,))
    if user is not None:
        cache.set(key, json.dumps(user), ex=TTL)  # expire stale entries
    return user
```

On a write, the application updates the database and **invalidates (deletes)** the cache key (`cache.delete(key)`) rather than overwriting it in place, avoiding race conditions where two concurrent writers update the database and cache in opposite orders.

[Memcached](https://memcached.org/) is generally used in this manner.

Subsequent reads of data added to cache are fast.  Cache-aside is also referred to as lazy loading.  Only requested data is cached, which avoids filling up the cache with data that isn't requested.  (**Read-through** is a closely related lazy-loading variant where the cache provider or an inline cache library—such as AWS DAX or Hazelcast `MapLoader`—transparently fetches from the database on a miss instead of application code.)

##### Disadvantage(s): cache-aside

* Each cache miss results in three trips, which can cause a noticeable delay.
* Data can become stale if out-of-band database updates miss invalidation or if a delete races with an in-flight read miss.  This is mitigated by invalidating keys on writes (or via CDC) and always setting a time-to-live (TTL) to bound maximum staleness.
* When a node fails, it is replaced by a new, empty node, increasing latency until warmed.

#### Write-through

<p align="center">
  <img src="images/0vBc0hN.png" />
  <br/>
  <i><a href="https://speakerdeck.com/jboner/scalability-availability-and-stability-patterns/">Source: Scalability, availability, stability, patterns</a></i>
</p>

In a **true write-through cache** (such as an in-memory data grid like Hazelcast `MapStore` or a transparent proxy like DynamoDB Accelerator), the application treats the cache as the main data store, and the cache provider synchronously writes through to the database:

* Application adds/updates entry in cache
* Cache synchronously writes entry to data store
* Return

With standalone caches such as Redis or Memcached (which do not talk to the database directly), applications emulate write-through in a **data-access layer** that synchronously upserts the database and updates the cache in the same write path:

Application code:

```python
set_user(12345, "Alice", "alice@example.com")
```

Data-access wrapper code:

```python
def set_user(user_id, name, email):
    user = db.query(
        "INSERT INTO users (user_id, name, email) VALUES (%s, %s, %s) "
        "ON CONFLICT (user_id) DO UPDATE SET name = EXCLUDED.name, email = EXCLUDED.email "
        "RETURNING *",
        (user_id, name, email),
    )
    if user is not None:
        key = "user.{0}".format(user_id)
        cache.set(key, json.dumps(user), ex=TTL)
    return user
```

Write-through is a slower write operation because both stores are updated synchronously, but subsequent reads of just-written data are fast.  Users are generally more tolerant of latency when updating data than reading data.  Data in the cache stays fresh for serialized writes through this path, though application-emulated dual writes can still become stale on partial failures, concurrent out-of-order writers (mitigated with version checks or cache invalidation), or out-of-band DB updates.

##### Disadvantage(s): write-through

* When a new node is created due to failure or scaling, the new node will not contain existing entries until they are written or lazily loaded.  Cache-aside (or read-through) in conjunction with write-through can mitigate this issue.
* Most data written might never be read, polluting cache memory unless entries carry a TTL or LRU/LFU eviction.

#### Write-behind (write-back)

<p align="center">
  <img src="images/rgSrvjG.png" />
  <br/>
  <i><a href="https://speakerdeck.com/jboner/scalability-availability-and-stability-patterns/">Source: Scalability, availability, stability, patterns</a></i>
</p>

In write-behind, the application writes to the cache, and the cache asynchronously writes to the data store:

* Application adds/updates entry in cache (returns immediately)
* Cache asynchronously writes entry to the data store, improving write performance

##### Disadvantage(s): write-behind

* There could be data loss if the cache goes down prior to its contents hitting the data store.
* It is more complex to implement write-behind than it is to implement cache-aside or write-through.

#### Refresh-ahead

<p align="center">
  <img src="images/kxtjqgE.png" />
  <br/>
  <i><a href="https://www.slideshare.net/slideshow/from-cache-to-in-memory-data-grid-introduction-to-hazelcast/34802471">Source: From cache to in-memory data grid</a></i>
</p>

You can configure the cache to automatically refresh any recently accessed cache entry prior to its expiration.

Refresh-ahead can result in reduced latency vs read-through (where the cache itself loads misses from storage) if the cache can accurately predict which items are likely to be needed in the future.

##### Disadvantage(s): refresh-ahead

* Not accurately predicting which items are likely to be needed in the future can result in worse performance than without refresh-ahead.

### Cache failure modes and mitigations

* **[Cache stampede](https://en.wikipedia.org/wiki/Cache_stampede) (thundering herd / dog-piling)** - When a heavily accessed key expires, thousands of concurrent requests miss simultaneously and hammer the database with identical expensive queries.  Mitigate with **request coalescing** (`singleflight` / per-key mutex or lease so only one worker recomputes the value), **stale-while-revalidate** (serve slightly stale data while refreshing in the background), or [refresh-ahead](#refresh-ahead) / probabilistic early expiration.
* **Cache avalanche** - Many keys written together with the same fixed `TTL` expire at the exact same instant (or a cache node restarts empty), causing a sudden database load spike.  Mitigate by adding random **TTL jitter** (e.g., `TTL + random(0, jitter)`), pre-warming hot keys, and enforcing database circuit breakers or admission control.
* **Cache penetration** - Repeated queries for keys that do not exist in either the cache or the database miss on every request.  Mitigate by **negative caching** (caching a sentinel with a short TTL) or checking a **[Bloom filter](https://en.wikipedia.org/wiki/Bloom_filter)** before querying storage.
* **Hot-key skew** - A single viral key (e.g., a celebrity profile) maps to one cache shard and saturates that node's CPU or network bandwidth even at a 100% hit rate.  Mitigate with a short-TTL in-process **L1 local cache**, read replicas for hot shards, or splitting the key across `N` suffixed copies (`key#1..N`) chosen randomly on reads.

### Disadvantage(s): cache

* Need to maintain consistency between caches and the source of truth such as the database through [cache invalidation](https://en.wikipedia.org/wiki/Cache_invalidation).
* Cache invalidation is a difficult problem; there is additional complexity associated with when to update the cache.
* Need to make application changes such as adding Redis or Memcached.

### Source(s) and further reading

* [From cache to in-memory data grid](https://www.slideshare.net/slideshow/from-cache-to-in-memory-data-grid-introduction-to-hazelcast/34802471)
* [Scalable system design patterns](https://horicky.blogspot.com/2010/10/scalable-system-design-patterns.html)
* [Introduction to architecting systems for scale](https://lethain.com/introduction-to-architecting-systems-for-scale/)
* [Scalability, availability, stability, patterns](https://speakerdeck.com/jboner/scalability-availability-and-stability-patterns/)
* [Scalability](https://lecloud.tumblr.com/post/9246290032/scalability-for-dummies-part-3-cache)
* [AWS ElastiCache strategies](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html)
* [Wikipedia](https://en.wikipedia.org/wiki/Cache_(computing))

## Asynchronism

<p align="center">
  <img src="images/54GYsSx.png" />
  <br/>
  <i><a href="https://lethain.com/introduction-to-architecting-systems-for-scale/#platform_layer">Source: Intro to architecting systems for scale</a></i>
</p>

Asynchronous workflows help reduce request times for expensive operations that would otherwise be performed in-line.  They can also help by doing time-consuming work in advance, such as periodic aggregation of data.

### Message queues

Message queues receive, hold, and deliver messages to decouple producers from consumers.  If an operation is too slow to perform inline, you can use a message queue with the following workflow:

* An application publishes a job to the queue, then notifies the user of job status
* A worker picks up the job from the queue, processes it, then signals the job is complete

The user is not blocked and the job is processed in the background.  During this time, the client might optionally do optimistic UI updates to make it seem like the task has completed.  For example, if posting a tweet, the tweet could be instantly shown on your timeline while fan-out delivery to all of your followers runs asynchronously.

Modern messaging systems fall into two architectural models:

* **Queue-based brokers (RabbitMQ, Amazon SQS)** - The broker tracks per-message acknowledgement state and deletes messages once consumed.  Well-suited for point-to-point work distribution, flexible routing, per-message visibility timeouts/retries, and tasks with variable processing times.
* **Log-based event streaming ([Apache Kafka](https://kafka.apache.org/documentation/), Amazon Kinesis, Redpanda)** - Producers append records to partitioned, immutable on-disk commit logs retained by time or size rather than deleted on read.  Multiple independent **consumer groups** read sequentially by advancing their own per-partition offset, enabling high-throughput sequential I/O, **event replay**, stream processing, and strict **ordering within a partition** (with consumer parallelism within a group bounded by the topic's partition count).

Common implementations:

* **[Redis](https://redis.io/)** - **Redis Pub/Sub** is fire-and-forget (messages are dropped if subscribers are disconnected), whereas **[Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/)** adds persistent append-only logs, consumer groups, and explicit `XACK` acknowledgements—though asynchronous replication can still lose un-replicated writes during a primary crash.
* **[RabbitMQ](https://www.rabbitmq.com/)** - Traditional message broker supporting flexible exchange routing (direct, topic, fanout, headers) and multiple protocols (AMQP, MQTT, STOMP); available self-hosted or as a managed service (e.g., Amazon MQ, CloudAMQP).
* **[Amazon SQS](https://aws.amazon.com/sqs/)** - Fully managed queue service.  Standard queues offer nearly unlimited throughput and at-least-once delivery (possible duplicates and best-effort ordering).  [SQS FIFO queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-fifo-queues.html) offer strict ordering per message group (`MessageGroupId`) and deduplication within a 5-minute interval; default FIFO mode caps a queue at 300 TPS (3,000 msg/s batched) per API action, while [high throughput mode](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/high-throughput-fifo.html) partitions by `MessageGroupId` (up to 300 TPS / 3,000 msg/s per partition) up to [regional limits](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html) of 70,000 TPS non-batched (700,000 msg/s batched with 10 messages per call) in select regions (2,400 TPS default in other regions).
* **[Apache Kafka](https://kafka.apache.org/documentation/)** - Distributed partitioned event log built for high-throughput event streaming, multi-consumer fan-out, audit/CDC pipelines, and replayable state reconstruction.

Production consumers should bound delivery attempts and route repeatedly failing ("poison-pill") payloads to a **[dead-letter queue (DLQ)](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html)** for inspection and alerting rather than blocking a partition or exhausting workers indefinitely.

### Task queues

Task queues layer a worker execution framework on top of a message broker: they serialize function calls and arguments, dispatch them to background worker pools, manage retries and cron-like scheduling, and optionally persist task results.

* **[Celery](https://docs.celeryq.dev/en/stable/)** supports task scheduling, routing, and retries primarily for Python (using brokers such as Redis or RabbitMQ).
* For multi-step, long-running stateful workflows requiring durable timers, compensation (sagas), and crash recovery across services, durable execution engines such as **[Temporal](https://temporal.io/)** persist workflow event history rather than relying on ad-hoc chained queues.

### Back pressure

If queues start to grow significantly, the queue size can become larger than memory, resulting in cache misses, disk reads, and even slower performance.  [Back pressure](https://mechanical-sympathy.blogspot.com/2012/05/apply-back-pressure-when-overloaded.html) protects system stability by bounding queue depth and shedding or throttling excess load, maintaining high throughput and predictable latency for accepted work.  Once capacity limits are reached, servers reject or throttle excess requests (e.g., `HTTP 429 Too Many Requests` or `HTTP 503 Service Unavailable` with a `Retry-After` header).  Clients should retry with bounded attempts using [exponential backoff](https://en.wikipedia.org/wiki/Exponential_backoff) **and [random jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)** so retrying clients do not wake up in synchronized waves (**retry storms**).

### Idempotent operations

Designing operations to be [idempotent](https://en.wikipedia.org/wiki/Idempotence#Computer_science_meaning) (safe to apply multiple times without changing the outcome beyond the first execution) is essential when using message or task queues that provide *at-least-once* delivery—common in distributed and multi-region systems where deduplication adds coordination cost.  Examples include idempotency keys recorded in the same database transaction as the state update, conditional writes (compare-and-swap / version checks), or unique constraints.

**[Google Cloud Pub/Sub](https://cloud.google.com/pubsub)** defaults to *at-least-once* delivery; optional [exactly-once delivery](https://docs.cloud.google.com/pubsub/docs/exactly-once-delivery) is available within a single cloud region for pull subscriptions (including StreamingPull, not push or export subscriptions).  Note that broker-level "exactly-once" delivery or stream transactions only deduplicate *within the messaging layer*: a worker can still crash or have its ack deadline expire after executing an external side effect (charging a card, sending an email, updating a separate database) and before its acknowledgement reaches the broker, so end-to-end **effectively-once** processing across external systems always requires idempotent consumers.

### Transactional outbox pattern

When a service updates a database and publishes an event to a message queue (a **dual write**), one operation can succeed while the other fails, leaving state inconsistent.  The [transactional outbox pattern](https://www.decodable.co/blog/revisiting-the-outbox-pattern) avoids distributed two-phase commit by turning the two operations into a single local ACID database transaction:

1. Write the domain state change and an event row to an `outbox` table within the **same local ACID database transaction**.
2. Commit the transaction atomically so either both writes persist or neither does.
3. A separate **message relay** reads committed, unpublished rows—either by polling the `outbox` table or via log-based **Change Data Capture (CDC)** (e.g., Debezium reading the write-ahead log)—and publishes them to the message broker.
4. Record relay progress—mark or delete published rows when polling, or advance the transaction-log offset under CDC—and prune old outbox rows periodically.

Because the relay may crash after publishing and before recording completion, the outbox pattern provides **at-least-once delivery**, not exactly-once delivery.  Downstream consumers must therefore be **[idempotent](#idempotent-operations)** (e.g., deduplicating by event ID).

### Disadvantage(s): asynchronism

* Use cases such as inexpensive calculations and real-time workflows might be better suited for synchronous operations, as introducing queues can add delays and complexity.

### Source(s) and further reading

* [It's all a numbers game](https://www.youtube.com/watch?v=1KRYH75wgy4)
* [Applying back pressure when overloaded](https://mechanical-sympathy.blogspot.com/2012/05/apply-back-pressure-when-overloaded.html)
* [Little's law](https://en.wikipedia.org/wiki/Little%27s_law)
* [What is the difference between a message queue and a task queue?](https://www.quora.com/What-is-the-difference-between-a-message-queue-and-a-task-queue-Why-would-a-task-queue-require-a-message-broker-like-RabbitMQ-Redis-Celery-or-IronMQ-to-function)

## Communication

<p align="center">
  <img src="images/5KeocQs.jpg" />
  <br/>
  <i><a href="https://en.wikipedia.org/wiki/OSI_model">Source: OSI 7 layer model</a></i>
</p>

### Hypertext transfer protocol (HTTP)

HTTP is a method for encoding and transporting data between a client and a server.  It is a request/response protocol: clients issue requests and servers issue responses with relevant content and completion status info about the request.  HTTP is self-contained, allowing requests and responses to flow through many intermediate routers and servers that perform load balancing, caching, encryption, and compression.

A basic HTTP request consists of a verb (method) and a resource (endpoint).  Below are the common HTTP verbs ([RFC 9110](https://datatracker.ietf.org/doc/html/rfc9110)):

| Verb | Description | Idempotent* | Safe | Cacheable** |
|---|---|---|---|---|
| GET | Reads a resource | Yes | Yes | Yes |
| POST | Creates a resource or triggers a process that handles data | No | No | Only with explicit freshness headers (rarely cached in practice) |
| PUT | Creates or replaces a resource | Yes | No | No |
| PATCH | Partially updates a resource | No (not guaranteed) | No | Only with explicit freshness + matching `Content-Location` ([RFC 5789](https://datatracker.ietf.org/doc/html/rfc5789)) |
| DELETE | Deletes a resource | Yes | No | No |

*Repeating an identical request multiple times has the same intended effect on **server state** as a single request (even if subsequent HTTP status codes differ, such as `DELETE` returning `204 No Content` then `404 Not Found`).

**In practice ([RFC 9111](https://datatracker.ietf.org/doc/html/rfc9111)), browsers, reverse proxies, and CDNs cache `GET` (and `HEAD`) responses, while unsafe methods (`POST`, `PUT`, `PATCH`, `DELETE`) invalidate stored cache entries for the target URI.

HTTP is an application-layer protocol whose wire transport has evolved across three major versions:

* **HTTP/1.1** (over **TCP**) - Text-based framing with persistent (`keep-alive`) connections.  Requests on a single connection are serialized, causing **HTTP head-of-line (HOL) blocking** (browsers open ~6 parallel TCP connections per origin to compensate).
* **[HTTP/2](https://datatracker.ietf.org/doc/html/rfc9113)** (over **TCP** + TLS) - Binary framing that **multiplexes** many concurrent request/response streams over a **single TCP connection** with **HPACK** header compression and stream prioritization.  Eliminates HTTP-layer HOL blocking, but a single lost TCP packet still stalls *all* multiplexed streams until retransmitted (**TCP-layer HOL blocking**).
* **[HTTP/3](https://datatracker.ietf.org/doc/html/rfc9114)** (over **[QUIC](https://datatracker.ietf.org/doc/html/rfc9000)** / **UDP**) - Runs over QUIC in user space atop UDP with built-in **TLS 1.3** (**1-RTT** handshake, **0-RTT** resumption).  Streams are recovered independently so packet loss blocks only the affected stream (no cross-stream TCP HOL blocking), and **Connection IDs** allow seamless **connection migration** across network/IP changes (e.g., Wi-Fi to cellular).

#### Source(s) and further reading: HTTP

* [What is HTTP?](https://www.f5.com/glossary/hypertext-transfer-protocol-http)
* [RFC 9110: HTTP Semantics](https://datatracker.ietf.org/doc/html/rfc9110)
* [MDN: HTTP request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods)

### Real-time and server-push communication

Standard HTTP is client-initiated request/response.  When servers need to push timely updates to clients (notifications, chat, live dashboards, collaborative editing, token streaming), choose among four patterns:

| Pattern | Direction & Transport | Best fit | Key trade-offs |
|---|---|---|---|
| **Short polling** | Client polls via periodic HTTP `GET` | Low-frequency status checks | Stateless and trivial to cache/load-balance, but wastes bandwidth/requests and bounds latency by poll interval |
| **Long polling** | Server holds HTTP request open until data arrives or timeout, then client reconnects | Moderate update rates where persistent sockets aren't supported | Near-real-time over plain HTTP, but ties up server connections and repeats HTTP request overhead under frequent updates |
| **[Server-Sent Events (SSE)](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)** | Unidirectional **server -> client** stream (`text/event-stream`) over long-lived HTTP | Live feeds, notifications, tickers, LLM token streaming | Multiplexes cleanly over HTTP/2 and HTTP/3, works with standard HTTP auth/proxies, and includes browser `EventSource` auto-reconnect (`Last-Event-ID`); text-only and client -> server still uses separate HTTP calls |
| **[WebSockets](https://datatracker.ietf.org/doc/html/rfc6455)** | Persistent **full-duplex** bidirectional framing (text/binary) over TCP (`101 Switching Protocols` upgrade) | High-frequency two-way interaction (chat, multiplayer games, collaborative editing) | Lowest framing overhead for two-way messaging, but stateful connections complicate L7 load balancing, connection draining, and horizontal scaling (requiring a pub/sub backplane or sticky routing) |

For sub-second peer-to-peer audio, video, or unreliable data channels directly between browsers/devices (bypassing server relay where NAT traversal succeeds), systems typically use **WebRTC** over UDP.

### Transmission control protocol (TCP)

<p align="center">
  <img src="images/JdAsdvG.jpg" />
  <br/>
  <i><a href="https://web.archive.org/web/20200420091003/https://wildbunny.co.uk/blog/2012/10/09/how-to-make-a-multi-player-game-part-1/">Source: How to make a multiplayer game</a></i>
</p>

TCP is a connection-oriented **byte-stream** protocol over an [IP network](https://en.wikipedia.org/wiki/Internet_Protocol).  A connection is established (3-way `SYN` / `SYN-ACK` / `ACK`) and terminated using a [handshake](https://en.wikipedia.org/wiki/Handshake_(computing)).  While the connection remains alive, bytes sent are delivered to the application as an ordered, duplicate-free stream (requiring the application protocol to frame message boundaries) through:

* Sequence numbers and [checksum fields](https://en.wikipedia.org/wiki/Transmission_Control_Protocol#Checksum_computation) on each TCP segment
* [Acknowledgement](https://en.wikipedia.org/wiki/Acknowledgement_(data_networks)) packets and automatic retransmission

If the sender does not receive an acknowledgement in time, it retransmits unacknowledged segments; after repeated timeouts, the connection is aborted and an error is surfaced.  TCP also implements [flow control](https://en.wikipedia.org/wiki/Flow_control_(data)) (protecting a slow receiver) and [congestion control](https://en.wikipedia.org/wiki/Network_congestion#Congestion_control) (protecting the network).  Connection setup, head-of-line ordering, and retransmission add latency compared with UDP.

Maintaining huge numbers of idle or per-thread TCP connections consumes kernel/application memory and file descriptors (for example, between web servers and a [Memcached](https://memcached.org/) cluster).  [Connection pooling](https://en.wikipedia.org/wiki/Connection_pool), request multiplexing, and event-driven non-blocking I/O (`epoll` / `kqueue`) are standard mitigations; [Facebook's 2013 Memcache architecture](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf) also used UDP for internal `get` requests inside an isolated data center (note that Memcached disabled UDP by default in 2018 due to internet-facing amplification DDoS risks).

TCP is useful for applications that require reliable, ordered delivery, such as HTTP/1.1 and HTTP/2 web traffic, database connections, SMTP, FTP, and SSH.

Use TCP over UDP when:

* You need all data to arrive intact without application-level retransmission
* You need data delivered strictly in order
* You want built-in flow control and congestion control

### User datagram protocol (UDP)

<p align="center">
  <img src="images/yzDrJtA.jpg" />
  <br/>
  <i><a href="https://web.archive.org/web/20200420091003/https://wildbunny.co.uk/blog/2012/10/09/how-to-make-a-multi-player-game-part-1/">Source: How to make a multiplayer game</a></i>
</p>

UDP is connectionless and unreliable ("best-effort").  Unlike TCP's byte stream, UDP **preserves message boundaries** (each read yields one discrete datagram) and checks integrity via a per-datagram checksum (mandatory in IPv6, optional in IPv4) so corrupted datagrams are discarded, but provides **no delivery, ordering, duplicate-suppression, or congestion-control guarantees**.  Datagrams may arrive out of order, duplicated, or not at all; avoiding handshake and retransmission state gives UDP minimal header (8 bytes) and latency overhead.

UDP also supports **broadcast** (all devices on a local subnet) and **multicast** (one-to-many group routing), which point-to-point TCP cannot do.  Broadcast is used by [DHCP](https://en.wikipedia.org/wiki/Dynamic_Host_Configuration_Protocol) before a client has been assigned an IP address.

UDP works well for **live interactive media** (VoIP, WebRTC video conferencing), real-time multiplayer games, DNS lookups, and as the user-space transport substrate for **[QUIC](https://datatracker.ietf.org/doc/html/rfc9000) (HTTP/3)**.  (By contrast, **on-demand video streaming** such as Netflix or YouTube via HLS / MPEG-DASH runs over **HTTP on TCP or QUIC**, trading a small client buffer for reliable adaptive-bitrate segment delivery.)

Use UDP over TCP when:

* You need the lowest latency (no connection handshake or TCP head-of-line stalls)
* Late data is worse than lost data (e.g., live voice/video frames or game state snapshots)
* You want to implement custom reliability, encryption, or stream multiplexing in user space (e.g., QUIC)
* You need broadcast or multicast delivery, or can tolerate lost and out-of-order datagrams

#### Source(s) and further reading: TCP and UDP

* [Networking for game programming](https://gafferongames.com/post/udp_vs_tcp/)
* [Key differences between TCP and UDP protocols](https://www.cyberciti.biz/faq/key-differences-between-tcp-and-udp-protocols/)
* [Difference between TCP and UDP](https://stackoverflow.com/questions/5970383/difference-between-tcp-and-udp)
* [Transmission control protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol)
* [User datagram protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol)
* [Scaling Memcache at Facebook](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf) ([course mirror](https://www.cs.bu.edu/~jappavoo/jappavoo.github.com/451/papers/memcache-fb.pdf))
* [What every developer should know about TCP](https://robertovitillo.com/what-every-developer-should-know-about-tcp/)

### Remote procedure call (RPC)

<p align="center">
  <img src="images/iF4Mkb5.png" />
  <br/>
  <i><a href="https://puncsky.github.io/blog/2016/02/14/crack-the-system-design-interview/">Source: Crack the system design interview</a></i>
</p>

In an RPC, a client causes a procedure to execute on a different address space, usually a remote server.  The procedure is coded as if it were a local procedure call, abstracting away network serialization and transport details from the client program.  Because remote calls are orders of magnitude slower and subject to partial network failure, timeouts, and retries, callers must still treat RPCs differently from in-process function calls.  Popular RPC frameworks include [gRPC](https://grpc.io/) (typically paired with binary [Protocol Buffers](https://protobuf.dev/) over HTTP/2), [Thrift](https://thrift.apache.org/), and [Avro IPC](https://avro.apache.org/docs/).

Classic unary RPC follows a request-response lifecycle (while modern frameworks such as gRPC also support server streaming, client streaming, and bidirectional streaming over HTTP/2):

* **Client program** - Calls the generated client stub procedure.
* **Client stub procedure** - Marshals (serializes) the target method and typed arguments into a request message.
* **Client communication module** - Transports the message over the network to the server.
* **Server communication module** - Passes incoming frames/packets to the server stub.
* **Server stub procedure** - Unmarshals the request, invokes the matching server implementation with the decoded arguments, and marshals the return value (or status error) back in reverse.

Sample HTTP/JSON-style RPC calls (contrasted with REST resource URIs; binary frameworks like gRPC instead send Protobuf-encoded frames over HTTP/2 `POST /package.Service/Method`):

```
GET /someoperation?data=anId

POST /anotheroperation
{
  "data": "anId",
  "anotherdata": "another value"
}
```

RPC is focused on exposing **behaviors** (actions/procedures).  RPC frameworks are widely favored for internal **service-to-service (east-west)** microservice communication.

Use RPC (such as gRPC) over REST when:

* High-throughput, low-latency internal service communication benefits from compact binary serialization (Protobuf/Thrift) over verbose text JSON.
* You want strongly typed IDL contracts (`.proto`) with automatic multi-language client/server stub generation and numbered-field schema evolution.
* You need HTTP/2 stream multiplexing, server/client/bidirectional streaming, or built-in deadline and cancellation propagation across service hops.

HTTP APIs following **REST** (or **GraphQL**) tend to be used more often for public and browser-facing (**north-south**) APIs.

#### Disadvantage(s): RPC

* Clients can become more tightly coupled to service method signatures and generated stubs unless strict backward-compatible IDL evolution rules (e.g., never reusing Protobuf field numbers) are enforced.
* A new procedure is typically defined for each distinct operation or access pattern.
* Binary wire payloads (like Protobuf) are not human-readable in basic packet/curl logs, requiring schema definitions or reflection tooling (e.g., `grpcurl`) to inspect and debug, and browsers cannot call standard HTTP/2 gRPC directly without a `gRPC-Web` proxy.
* Standard HTTP intermediaries and caches do not cache `POST`-based RPC calls out of the box—requiring extra effort to ensure [RPC calls are properly cached](https://web.archive.org/web/20170608193645/http://etherealbits.com/2012/12/debunking-the-myths-of-rpc-rest/) on proxies such as [Squid](https://www.squid-cache.org/).

### Representational state transfer (REST)

REST is an architectural style enforcing a client/server model where the client acts on a set of resources managed by the server.  The server provides representations of resources and standard operations to inspect or manipulate them.  Requests must be **stateless** (each request carries all context needed to process it, with no client session state stored on the server), and responses must explicitly or implicitly declare whether they are **cacheable**.

There are four qualities of a uniform RESTful interface:

* **Identify resources (URI in HTTP)** - expose stable, noun-based resource URIs (e.g., `/persons` and `/persons/1234`) rather than encoding action verbs in paths.
* **Manipulate resources through representations (Verbs in HTTP)** - apply standard HTTP methods, headers, and media-type payloads to resource URIs.
* **Self-descriptive messages (status codes and headers in HTTP)** - use standard HTTP status codes, content-type headers, and cache directives rather than custom envelopes.
* **[HATEOAS](https://en.wikipedia.org/wiki/HATEOAS) (Hypermedia as the Engine of Application State)** - responses include hypermedia links guiding available actions/state transitions.

Sample REST calls:

```
GET /someresources/anId

PUT /someresources/anId
{"anotherdata": "another value"}
```

REST is focused on exposing **data as resources**.  It minimizes coupling between client and server and is the dominant style for public HTTP APIs.  REST uses a uniform interface of URIs, [representation metadata in headers](https://github.com/for-GET/know-your-http-well/blob/master/headers.md), and standard HTTP verbs (`GET`, `POST`, `PUT`, `DELETE`, `PATCH`).  Being stateless, REST scales horizontally behind load balancers and integrates natively with browser/CDN HTTP caching.

#### Disadvantage(s): REST

* With REST focused on resource hierarchies, complex queries or cross-resource filters (e.g., returning all updated records from the past hour matching a complex set of event predicates) do not map cleanly to simple paths and require query parameters or dedicated search `POST` endpoints.
* State transitions or procedural commands (e.g., archiving expired documents, transferring funds) do not always fit CRUD verbs naturally without modeling state-transition sub-resources.
* **Under-fetching** - Rendering a view backed by nested or related resources (e.g., a blog post, its author, and its comments) can require multiple client-server round trips unless custom aggregated endpoints (**Backend for Frontend / BFF**) or `?include=` expansions are added.
* **Over-fetching and versioning** - Fixed resource representations return every field even when a mobile client needs only two fields, bloating payloads unless sparse fieldsets (`?fields=`) are supported, and breaking schema changes require API versioning.  (**[GraphQL](https://graphql.org/)** addresses under- and over-fetching by letting clients query exact nested fields in a single request, trading away simple URL-based HTTP `GET` caching and requiring server-side N+1 batching (`DataLoader`) and query-depth/cost limits.)

### RPC and REST calls comparison

| Operation | RPC | REST |
|---|---|---|
| Signup    | **POST** /signup | **POST** /persons |
| Resign    | **POST** /resign<br/>{<br/>"personid": "1234"<br/>} | **DELETE** /persons/1234 |
| Read a person | **GET** /readPerson?personid=1234 | **GET** /persons/1234 |
| Read a person’s items list | **GET** /readUsersItemsList?personid=1234 | **GET** /persons/1234/items |
| Add an item to a person’s items | **POST** /addItemToUsersItemsList<br/>{<br/>"personid": "1234",<br/>"itemid": "456"<br/>} | **POST** /persons/1234/items<br/>{<br/>"itemid": "456"<br/>} |
| Update an item    | **POST** /modifyItem<br/>{<br/>"itemid": "456",<br/>"key": "value"<br/>} | **PUT** /items/456<br/>{<br/>"key": "value"<br/>} |
| Delete an item | **POST** /removeItem<br/>{<br/>"itemid": "456"<br/>} | **DELETE** /items/456 |

<p align="center">
  <i><a href="https://apihandyman.io/do-you-really-know-why-you-prefer-rest-over-rpc/">Source: Do you really know why you prefer REST over RPC</a></i>
</p>

#### Source(s) and further reading: REST and RPC

* [Do you really know why you prefer REST over RPC](https://apihandyman.io/do-you-really-know-why-you-prefer-rest-over-rpc/)
* [When are RPC-ish approaches more appropriate than REST?](https://softwareengineering.stackexchange.com/a/181186)
* [REST vs JSON-RPC](https://stackoverflow.com/questions/15056878/rest-vs-json-rpc)
* [Debunking the myths of RPC and REST](https://web.archive.org/web/20170608193645/http://etherealbits.com/2012/12/debunking-the-myths-of-rpc-rest/)
* [What are the drawbacks of using REST](https://www.quora.com/What-are-the-drawbacks-of-using-RESTful-APIs)
* [Crack the system design interview](https://puncsky.github.io/blog/2016/02/14/crack-the-system-design-interview/)
* [Thrift](https://engineering.fb.com/2014/02/20/open-source/under-the-hood-building-and-open-sourcing-fbthrift/)
* [Why REST for internal use and not RPC](https://arstechnica.com/civis/threads/why-rest-for-internal-use-and-not-rpc.1190508/)

## Security

Security is about trading latency, operational complexity, or convenience against risk and blast radius.  Identify assets, trust boundaries, and failure modes early—a practice known as [threat modeling](https://en.wikipedia.org/wiki/Threat_model).

Core principles include [defense in depth](https://en.wikipedia.org/wiki/Defense_in_depth_(computing)), the principle of [least privilege](https://en.wikipedia.org/wiki/Principle_of_least_privilege), and the fundamentals below:

### Authentication and authorization

* **Authentication (AuthN) vs authorization (AuthZ)** - AuthN verifies *who* the caller is; AuthZ verifies *what* that caller may access.  Enforce object- and action-level authorization on every request to prevent broken object-level authorization (**BOLA**, `#1` in [OWASP API Security](https://api-security.owasp.org/)).
* **Stateful session cookies vs stateless tokens ([JWT](https://datatracker.ietf.org/doc/html/rfc7519))**:
    * *Server-side sessions* store session state in a shared store (e.g., Redis) and send an opaque session ID in a `Secure`, `HttpOnly`, `SameSite` cookie (paired with [CSRF](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) protection).  Revocation is immediate, at the cost of a store lookup per request.
    * *Signed JWT access tokens* allow API gateways and microservices to verify claims statelessly via public keys, avoiding per-request session lookups—at the trade-off that issued JWTs cannot be individually revoked before expiration without a deny-list.  Keep JWT TTLs short (minutes), pair them with rotatable server-tracked refresh tokens, and never place secrets in unencrypted JWT payloads (standard JWS tokens are Base64URL-encoded and signed, not encrypted).
* **Delegated authorization and federated identity** - Use [OAuth 2.0](https://datatracker.ietf.org/doc/html/rfc6749) (Authorization Code flow with PKCE for browser/mobile clients) for scoped delegated access, and [OpenID Connect (OIDC)](https://openid.net/developers/how-connect-works/) on top of OAuth 2.0 for user authentication.
* **Access-control models** - Use **RBAC** (role-based) for coarse organizational roles and **ABAC** or relationship-based access control (**ReBAC**) for fine-grained resource permissions.

### Secure input handling

Prevents [SQL injection](https://en.wikipedia.org/wiki/SQL_injection), [SSRF](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html), [directory traversal](https://en.wikipedia.org/wiki/Directory_traversal_attack), [buffer overflow](https://en.wikipedia.org/wiki/Buffer_overflow)/over-read (e.g., [Heartbleed](https://en.wikipedia.org/wiki/Heartbleed)), and data corruption, and acts as defense in depth alongside output encoding.

* Enforce bounds checking (payload sizes, min/max values, list lengths, pagination limits).
* Use strict schema and domain validation (prefer allowlisting over denylisting; avoid backtracking regexes that risk ReDoS).
* Use [parameterized SQL queries](https://en.wikipedia.org/wiki/SQL_injection#Parameterized_statements) (prepared statements) whenever queries include external input.
* When fetching user-supplied URLs or webhooks, prevent **SSRF** by resolving DNS at connect time and blocking private, loopback, link-local, and cloud-metadata IP ranges (e.g., `169.254.169.254`).

### Secure output handling

Prevents [XSS](https://en.wikipedia.org/wiki/Cross-site_scripting), MIME-sniffing attacks, information disclosure, and denial of service.

* Apply context-aware output encoding/escaping before inserting untrusted data into HTML, attributes, JavaScript, or CSS ([OWASP XSS Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)), and deploy a strict [`Content-Security-Policy` (CSP)](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html) with `X-Content-Type-Options: nosniff`.
* Return bounded-length, generic client error messages; log detailed diagnostics internally and never expose stack traces or internal identifiers.

### Protect data in transit

Prevents [man-in-the-middle attacks](https://en.wikipedia.org/wiki/Man-in-the-middle_attack), protocol downgrade attacks (e.g., SSL 3.0 [POODLE](https://en.wikipedia.org/wiki/POODLE)), eavesdropping, and [session hijacking](https://en.wikipedia.org/wiki/Session_hijacking).

* Enforce HTTPS with a valid [X.509 certificate](https://en.wikipedia.org/wiki/X.509) from a trusted [certificate authority](https://en.wikipedia.org/wiki/Certificate_authority) and enable `Strict-Transport-Security` (HSTS).
* Require **TLS 1.2+**—preferring **[TLS 1.3](https://datatracker.ietf.org/doc/html/rfc8446)** (1-RTT handshake, mandatory forward secrecy via ephemeral Diffie-Hellman, and removal of legacy CBC/RSA key-transport cipher suites)—and verify configuration with [SSL Labs](https://www.ssllabs.com/ssltest/).
* Under a **zero-trust** internal network model, encrypt and authenticate service-to-service traffic using **mutual TLS (mTLS)** (often automated via a service mesh or workload identity).
* Set [`Secure` cookies](https://en.wikipedia.org/wiki/Secure_cookies) alongside `HttpOnly` and `SameSite`, and never pass tokens or PII in URLs (URLs leak via browser history, `Referer` headers, and proxy/server logs).

### Protect data at rest

Prevents unauthorized disclosure if disks, snapshots, or backups are compromised.

* Encrypt sensitive data on disk and in backups using vetted [cryptography libraries](https://en.wikipedia.org/wiki/Comparison_of_cryptography_libraries) and **[envelope encryption](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#enveloping)**: encrypt data with a per-object/volume data encryption key (DEK) whose plaintext never persists, encrypted under a rotatable key-encryption key (KEK) managed in a KMS or HSM.
* Store API keys and credentials in a dedicated secrets manager—never in source control, container images, or plaintext config files.
* Hash user passwords with a memory-hard, salted KDF such as **Argon2id** (or bcrypt/scrypt) per the [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).

### API and network edge protection

* Place databases, caches, and internal workers in private subnets unreachable from the public internet; restrict east-west traffic via security groups / network policies.
* Mitigate volumetric and application-layer DDoS at the edge using Anycast CDNs, WAF rules, and per-client [rate limiting](#rate-limiting).
* Configure CORS allowlists carefully for browser clients—remembering that CORS only restricts cross-origin browser reads and is **not** a substitute for server-side authentication or authorization.

### Source(s) and further reading: security

* [OWASP Top Ten](https://owasp.org/projects/top-ten)
* [OWASP API Security Project](https://api-security.owasp.org/)
* [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
* [RFC 8446 — TLS 1.3](https://datatracker.ietf.org/doc/html/rfc8446)
* [Basics of Web Application Security](https://martinfowler.com/articles/web-security-basics.html)
* [API security checklist](https://github.com/shieldfy/API-Security-Checklist)
* [Security guide for developers](https://github.com/FallibleInc/security-guide-for-developers)

## Rate limiting

Rate limiting controls how many requests a client (by user ID, API key, IP address, or tenant) can issue within a time window.  Enforced at the CDN, API gateway / [reverse proxy](#reverse-proxy-web-server), or service tier, rate limiting protects availability against DDoS attacks, credential stuffing, noisy neighbors, and runaway client retry storms while enforcing tiered quotas and cost budgets.

### Rate-limiting algorithms

| Algorithm | Mechanism | Pros | Cons |
|---|---|---|---|
| **Token bucket** | Bucket holds up to `b` tokens refilled at rate `r`; each request consumes 1 (or `k`) tokens | `O(1)` memory/time per key; accommodates short bursts up to `b` while bounding average rate `r` | Requires tuning both `r` and `b`; distributed check-and-decrement must be atomic |
| **Leaky bucket** | Requests enter a bounded FIFO queue drained at a constant rate | Smooths bursty traffic into a steady downstream outflow | Bursts add queueing delay and can starve fresh requests behind stale ones |
| **Fixed window counter** | Integer counter per `(key, time_bucket)` with window TTL | Simplest `O(1)` state (e.g., `INCR` + `EXPIRE`) | **Boundary burst**: traffic at the end of window `t` and start of `t + 1` can admit up to `2x` the limit in one window duration |
| **Sliding window log** | Sorted timestamps of accepted requests in `(now - W, now]` (e.g., Redis `ZSET`) | Exact rolling-window enforcement with no boundary spike | `O(limit)` memory per active key—expensive for high-volume tiers |
| **Sliding window counter** | Weighted sum of current fixed window and overlap fraction of previous fixed window | `O(1)` state (two counters) while suppressing boundary spikes | Approximates arrivals within the previous window as uniform |

### Distributed rate limiting

* **Atomicity across gateway nodes** - Separate `read` and `write` calls across multiple API-gateway instances race under concurrency and over-admit traffic.  Execute check-and-update atomically on a single shard (e.g., a Redis Lua script or single-command pipeline), partitioning keys across nodes with [consistent hashing](#consistent-hashing).
* **Hot keys and synchronization latency** - For ultra-high-QPS global keys, gateways can lease small local token batches or synchronize counters asynchronously at the cost of slight quota slack.
* **Fail-open vs fail-closed** - Decide explicitly whether requests are allowed (**fail-open**, preserving availability when the rate-limit store is unreachable) or rejected (**fail-closed**, prioritizing strict security/cost caps).
* **Client contract** - Return HTTP [`429 Too Many Requests`](https://datatracker.ietf.org/doc/html/rfc6585#section-4) with a [`Retry-After`](https://datatracker.ietf.org/doc/html/rfc9110#name-retry-after) header (and quota remaining/reset headers).  Clients should retry using **exponential backoff with random jitter** so throttled callers do not synchronize into periodic retry waves.

### Disadvantage(s): rate limiting

* Shared IP addresses (corporate NATs, mobile carrier-grade NAT, proxies) can cause IP-based rules to throttle legitimate users alongside abusive ones.
* Distributed state adds a network hop or operational dependency on an in-memory store unless local quotas are tolerated.
* Aggressive thresholds without `Retry-After` and client jitter can amplify load if naive clients retry immediately on failure.

### Source(s) and further reading: rate limiting

* [Scaling your API with rate limiters (Stripe)](https://stripe.com/blog/rate-limiters)
* [How we built rate limiting capable of scaling to millions of domains (Cloudflare)](https://blog.cloudflare.com/counting-things-a-lot-of-different-things/)
* [Rate limiting glossary and patterns (Redis)](https://redis.io/glossary/rate-limiting/)
* [RFC 6585 — HTTP 429 Too Many Requests](https://datatracker.ietf.org/doc/html/rfc6585#section-4)
* [Exponential Backoff And Jitter (AWS Architecture Blog)](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)

## Cost-aware system design

Designing for correctness and scale is necessary but not sufficient.  Real systems must also be **economically viable** at every traffic level.  Cost optimization is a first-class design concern because:

* Cloud and SaaS vendors charge in fundamentally different ways (per-seat, per-call, tiered, committed-use); picking the wrong model turns a profitable product into a money-losing one at scale.
* Many architectural patterns (fan-out, caching, async queues) exist *precisely* because they reduce cost, not only latency.
* Engineers who can reason about cost trade-offs are more effective in cross-functional product discussions.

### Pricing model taxonomy

| Model | Also called | Typical vendor examples | Cost driver |
|---|---|---|---|
| **Per-seat / flat-rate** | Subscription, per-user | Salesforce, GitHub Teams, most SaaS | Number of licensed users; cost is fixed per period |
| **Per-call / pay-per-use** | Consumption, metered | Stripe, Twilio, AWS Lambda, most REST APIs | Each invocation or unit of data |
| **Tiered / volume** | Bundled | SendGrid, Datadog | Discounted rate after threshold |
| **Committed-use / reserved** | Enterprise contract | AWS Savings Plans, GCP CUDs | Upfront commitment traded for lower unit price |
| **Freemium** | — | PagerDuty, Slack legacy | Free tier up to a limit; hard cost cliff |

### Per-seat vs per-call: break-even analysis

**Per-seat** is cheaper when a *small number of users* make *many calls*:

```
break_even_actions_per_user = per_seat_price_per_period / per_call_cost_per_action
```

**Example:** A search API costs `$0.002`/call and a per-seat license is `$20`/month.  The break-even volume is `$20 / $0.002 = 10,000` searches/user/month.  If users average 15,000 searches/month, per-call costs `$30` (per-seat saves 33%).  If users average 500 searches/month, per-call costs `$1` (per-seat is 20x more expensive).

Model your *distribution* of usage, not just the average—a heavy tail of power users can flip the decision.

### Fan-out and per-call cost

Fan-out (one inbound event triggers many outbound calls) multiplies per-call costs directly:

```
total_cost = inbound_events × fan_out_factor × cost_per_downstream_call
```

Strategies to control fan-out costs:

1. **Push-on-write only for active users** — Assemble feeds on read for inactive users to avoid wasted writes.
2. **Batch downstream calls** — Accumulate events briefly and issue batch requests where supported (e.g., SQS `SendMessageBatch`).
3. **Coalesce duplicate work** — Serve concurrent requests for the same resource from a single upstream fetch.
4. **Tier fan-out priority** — Route low-priority or inactive recipients to a cheaper asynchronous path.

### Cap-and-shed patterns for metered APIs

When a third-party API charges per call, unbounded usage becomes both a financial and operational risk.

#### Token-bucket rate limiter (client-side)

```python
import threading
import time


class BudgetRateLimiter:
    """Limits calls to an external metered API to stay within a cost budget."""

    def __init__(self, calls_per_second: float, max_burst: int = 10):
        if calls_per_second <= 0 or max_burst <= 0:
            raise ValueError("calls_per_second and max_burst must be positive")
        self.rate = float(calls_per_second)
        self.tokens = float(max_burst)
        self.max_tokens = float(max_burst)
        self.last_refill = time.monotonic()
        self._lock = threading.Lock()

    def _refill(self) -> None:
        now = time.monotonic()
        elapsed = now - self.last_refill
        self.tokens = min(self.max_tokens, self.tokens + elapsed * self.rate)
        self.last_refill = now

    def acquire(self, tokens: int = 1) -> bool:
        if tokens <= 0:
            raise ValueError("tokens must be positive")
        with self._lock:
            self._refill()
            if self.tokens >= tokens:
                self.tokens -= tokens
                return True
            return False
```

#### Spend circuit-breaker

```python
from collections import deque
from dataclasses import dataclass, field
from decimal import Decimal
import threading
import time


@dataclass
class SpendCircuitBreaker:
    budget_per_hour_usd: float | Decimal
    cost_per_call_usd: float | Decimal
    _budget: Decimal = field(init=False, repr=False)
    _cost: Decimal = field(init=False, repr=False)
    _window: deque = field(default_factory=deque, init=False, repr=False)
    _lock: threading.Lock = field(default_factory=threading.Lock, init=False, repr=False)

    def __post_init__(self) -> None:
        self._budget = Decimal(str(self.budget_per_hour_usd))
        self._cost = Decimal(str(self.cost_per_call_usd))
        if self._budget < 0 or self._cost <= 0:
            raise ValueError("budget_per_hour_usd must be >= 0 and cost_per_call_usd must be > 0")

    def _prune(self) -> None:
        cutoff = time.monotonic() - 3600  # 1-hour rolling window
        while self._window and self._window[0] < cutoff:
            self._window.popleft()

    @property
    def current_spend_usd(self) -> float:
        with self._lock:
            self._prune()
            return float(len(self._window) * self._cost)

    def allow(self) -> bool:
        with self._lock:
            self._prune()
            if (len(self._window) + 1) * self._cost > self._budget:
                return False  # circuit open — call would exceed hourly budget
            self._window.append(time.monotonic())
            return True  # circuit closed — call allowed
```

Note: Both snippets above enforce per-process in-memory limits; across `N` horizontally scaled replicas they allow up to `N * budget` unless coordinated via an atomic shared store (such as Redis) or allocated a `1 / N` per-instance budget share (and at very high call volumes, prefer fixed/sliding window counters over `O(calls)` timestamp deques).

#### Shedding strategies (least to most user impact)

| Strategy | Description | User impact |
|---|---|---|
| **Serve stale cache** | Return the most recent cached result without a fresh API call | Invisible if TTL is reasonable |
| **Probabilistic sampling** | Enrich only *p%* of requests; use heuristics for the rest | Slight quality degradation |
| **Priority queuing** | Shed low-priority traffic; guarantee quota for high-priority paths | Low-priority users see degraded service |
| **Graceful 429** | Return a retryable error with `Retry-After` header | Client must handle the error |
| **Feature flag disable** | Turn off the enrichment feature entirely until the budget resets | Feature unavailable |

### Flat-rate contracts vs pay-per-call

| | Predictable usage | Unpredictable usage |
|---|---|---|
| **High volume** | Flat-rate / committed-use contract | Pay-per-call + cap |
| **Low/medium volume** | Pay-per-call | Pay-per-call |
| **Prototype / pre-product** | Pay-per-call | Pay-per-call |

### Cost-allocation tagging

* **Tag external API calls and cloud resources** with the owning service, environment, feature, and (where privacy permits) tenant.
* **Track per-tenant unit economics** so heavy usage cannot silently push accounts negative.
* **Alert on cost anomalies** alongside latency and error-rate dashboards—runaway retry loops and unbounded autoscaling often surface in billing first.

### Cloud infrastructure cost drivers

* **Network egress and cross-AZ transfer** - Inbound traffic is typically free, but cross-availability-zone chatter/replication, NAT gateways, and internet egress often exceed compute spend in data-heavy systems.  Mitigate with CDN offload, AZ-aware service routing, private VPC gateway endpoints to object storage, and payload compression.
* **Storage tiering and lifecycle policies** - Keep only hot working sets in RAM or provisioned-IOPS NVMe/SSD; transition aging blobs, snapshots, and logs automatically to standard object storage and cold archival tiers with explicit retention TTLs.
* **Compute elasticity** - Cover predictable baseline load with committed-use/reserved capacity, autoscale stateless tiers with diurnal demand, and run fault-tolerant batch or queue workers on spot/preemptible instances.
* **Observability cardinality** - Bound high-cardinality metric labels (never use raw user IDs or request IDs as metric tags) and sample verbose debug logs and distributed traces; unthrottled telemetry frequently rivals production database cost.

### Source(s) and further reading: cost-aware system design

* [AWS Well-Architected Framework — Cost Optimization Pillar](https://docs.aws.amazon.com/wellarchitected/latest/framework/cost-optimization.html)
* [Stripe Engineering — Designing robust and predictable APIs with idempotency](https://stripe.com/blog/idempotency)
* [Twitter Engineering — Timelines at scale](https://www.infoq.com/presentations/Twitter-Timeline-Scalability)

## Appendix

You'll sometimes be asked to do 'back-of-the-envelope' estimates.  For example, you might need to determine how long it will take to generate 100 image thumbnails from disk or how much memory a data structure will take.  The **Powers of two table** and **Latency numbers every programmer should know** are handy references.

### Powers of two table

```
Power           Exact Value         Approx Value        Bytes
---------------------------------------------------------------
7                             128
8                             256
10                          1,024   1 thousand          1 KiB
16                         65,536                      64 KiB
20                      1,048,576   1 million           1 MiB
30                  1,073,741,824   1 billion           1 GiB
32                  4,294,967,296                       4 GiB
40              1,099,511,627,776   1 trillion          1 TiB
50          1,125,899,906,842,624   1 quadrillion       1 PiB
```

Note: IEC binary prefixes (`1 KiB = 1,024 B`) differ from SI decimal prefixes (`1 KB = 1,000 B`; divergence grows from `2.4%` at KiB/KB to `10.0%` at TiB/TB and `12.6%` at PiB/PB).  For back-of-the-envelope interview estimates, approximating `2^10 ≈ 10^3` is standard; remember that network bitrates always use decimal SI bits per second (`1 Gbps = 10^9 bits/s = 125 MB/s`).

#### Source(s) and further reading

* [Powers of two](https://en.wikipedia.org/wiki/Power_of_two)

### Latency numbers every programmer should know

```
Latency Comparison Numbers (~2012 baseline)
-------------------------------------------
L1 cache reference                           0.5 ns
Branch mispredict                            5   ns
L2 cache reference                           7   ns                      14x L1 cache
Mutex lock/unlock                           25   ns
Main memory reference                      100   ns                      14.3x L2 cache, 200x L1 cache
Compress 1 KB with Zippy (Snappy)        3,000   ns        3 μs
Send 1 KB over 1 Gbps network           10,000   ns       10 μs
Read 4 KB randomly from SSD            150,000   ns      150 μs          ~27 MB/s random (QD=1)
Read 1 MB sequentially from memory     250,000   ns      250 μs
Round trip within same datacenter      500,000   ns      500 μs
Read 1 MB sequentially from SSD      1,000,000   ns    1,000 μs    1 ms  ~1 GB/s seq, 4x memory
HDD seek                            10,000,000   ns   10,000 μs   10 ms  20x datacenter roundtrip
Read 1 MB sequentially from 1 Gbps  10,000,000   ns   10,000 μs   10 ms  40x memory, 10x SSD
Read 1 MB sequentially from HDD     20,000,000   ns   20,000 μs   20 ms  80x memory, 20x SSD
Send packet CA->Netherlands->CA    150,000,000   ns  150,000 μs  150 ms

Notes
-----
1 ns = 10^-9 seconds
1 μs = 10^-6 seconds = 1,000 ns
1 ms = 10^-3 seconds = 1,000 μs = 1,000,000 ns
```

Handy metrics derived from the ~2012 baseline above (note: throughput cannot in general be computed from single-request latency alone, especially for small transfers or concurrent queue depths):

* Read sequentially from HDD at 50 MB/s
* Read sequentially from 1 Gbps Ethernet at ~100 MB/s usable (125 MB/s theoretical max)
* Read sequentially from SSD at 1 GB/s
* Read sequentially from main memory at 4 GB/s
* 6-7 world-wide round trips per second
* 2,000 round trips per second within a data center

Modern (~2026) datacenter context—what shifted vs what stayed physics-bound:

* **NVMe SSDs** reduce 4 KB random read latency to ~10–25 μs, sustain 500K–1M+ concurrent random IOPS across high queue depth, and stream sequentially at ~3–7+ GB/s (~150–300 μs per MB).
* **Datacenter networks and memory bandwidth** routinely run at 10–100+ Gbps Ethernet (~0.1–1 ms per 1 MB serialized) and 50–100+ GB/s multi-channel DDR4/DDR5 per socket, while fast codecs ([Snappy](https://github.com/google/snappy), LZ4, Zstd) compress at ~0.5–2+ GB/s per core.
* **Physics- and mechanics-bound latencies barely moved**: random DRAM access (~60–100 ns), intra-datacenter RTT (~100–500 μs), cross-continent fiber RTT (~150 ms CA↔NL), and rotational HDD seek (~10 ms) remain the same order of magnitude.

#### Latency numbers visualized

![Latency numbers every programmer should know](images/k0t1e.png)

#### Source(s) and further reading

* [Latency numbers every programmer should know - 1](https://gist.github.com/jboner/2841832)
* [Latency numbers every programmer should know - 2](https://gist.github.com/hellerbarde/2843375)
* [Designs, lessons, and advice from building large distributed systems](https://www.cs.cornell.edu/projects/ladis2009/talks/dean-keynote-ladis2009.pdf)
* [Software Engineering Advice from Building Large-Scale Distributed Systems](https://static.googleusercontent.com/media/research.google.com/en//people/jeff/stanford-295-talk.pdf)

### Additional system design interview questions

> Common system design interview questions, with links to resources on how to solve each.

| Question | Reference(s) |
|---|---|
| Design a file sync service like Dropbox | [youtube.com](https://www.youtube.com/watch?v=PE4gwstWhmc) |
| Design a search engine like Google | [queue.acm.org](https://queue.acm.org/detail.cfm?id=988407)<br/>[stackexchange.com](https://softwareengineering.stackexchange.com/questions/38324/interview-question-how-would-you-implement-google-search)<br/>[ardendertat.com](https://www.ardendertat.com/2012/01/11/implementing-search-engines/)<br/>[research.google](https://research.google/pubs/the-anatomy-of-a-large-scale-hypertextual-web-search-engine/) |
| Design a scalable web crawler like Google | [quora.com](https://www.quora.com/How-can-I-build-a-web-crawler-from-scratch)<br/>[youtube.com](https://www.youtube.com/watch?v=BKZxZwUgL3Y) |
| Design Google docs | [code.google.com](https://web.archive.org/web/20160114051031/https://code.google.com/p/google-mobwrite/)<br/>[neil.fraser.name](https://neil.fraser.name/writing/sync/) |
| Design a key-value store like Redis | [codecapsule.com](https://codecapsule.com/2012/11/07/ikvs-implementing-a-key-value-store-table-of-contents/)<br/>[allthingsdistributed.com](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf) |
| Design a cache system like Memcached | [slideshare.net](https://www.slideshare.net/oemebamo/introduction-to-memcached) |
| Design a recommendation system like Amazon's | [hulu.com](https://web.archive.org/web/20170406065247/http://tech.hulu.com/blog/2011/09/19/recommendation-system.html)<br/>[ijcai13.org](https://web.archive.org/web/20200414125409/http://ijcai13.org/files/tutorial_slides/td3.pdf) |
| Design a tinyurl system like Bitly | [n00tc0d3r.blogspot.com](https://n00tc0d3r.blogspot.com/2013/09/big-data-tinyurl.html) |
| Design a chat app like WhatsApp | [highscalability.com](https://highscalability.com/the-whatsapp-architecture-facebook-bought-for-19-billion/) |
| Design a picture sharing system like Instagram | [highscalability.com](https://highscalability.com/flickr-architecture/)<br/>[highscalability.com](https://highscalability.com/instagram-architecture-14-million-users-terabytes-of-photos/) |
| Design the Facebook news feed function | [quora.com](https://www.quora.com/What-are-best-practices-for-building-something-like-a-News-Feed)<br/>[quora.com](https://www.quora.com/Activity-Streams/What-are-the-scaling-issues-to-keep-in-mind-while-developing-a-social-network-feed)<br/>[slideshare.net](https://www.slideshare.net/danmckinley/etsy-activity-feeds-architecture) |
| Design the Facebook timeline function | [engineering.fb.com](https://engineering.fb.com/2012/01/05/web/building-timeline-scaling-up-to-hold-your-life-story/)<br/>[highscalability.com](https://highscalability.com/facebook-timeline-brought-to-you-by-the-power-of-denormaliza/) |
| Design the Facebook chat function | [erlang-factory.com](https://www.erlang-factory.com/upload/presentations/31/EugeneLetuchy-ErlangatFacebook.pdf)<br/>[engineering.fb.com](https://engineering.fb.com/2008/05/13/web/facebook-chat/) |
| Design a graph search function like Facebook's | [engineering.fb.com](https://engineering.fb.com/2013/03/06/core-infra/under-the-hood-building-out-the-infrastructure-for-graph-search/)<br/>[engineering.fb.com](https://engineering.fb.com/2013/03/14/core-infra/under-the-hood-indexing-and-ranking-in-graph-search/)<br/>[engineering.fb.com](https://engineering.fb.com/2013/04/29/web/under-the-hood-the-natural-language-interface-of-graph-search/) |
| Design a content delivery network like Cloudflare | [figshare.com](https://figshare.com/articles/Globally_distributed_content_delivery/6605972) |
| Design a trending topic system like Twitter's | [michael-noll.com](https://michael-noll.com/blog/2013/01/18/implementing-real-time-trending-topics-in-storm/)<br/>[snikolov.wordpress.com](https://snikolov.wordpress.com/2012/11/14/early-detection-of-twitter-trends/) |
| Design a distributed unique ID generation system (like Twitter Snowflake) | [blog.twitter.com](https://web.archive.org/web/20240128014338/https://blog.twitter.com/engineering/en_us/a/2010/announcing-snowflake)<br/>[github.com](https://github.com/twitter-archive/snowflake)<br/>[ietf.org](https://datatracker.ietf.org/doc/html/rfc9562) |
| Return the top k requests during a time interval | [cs.ucsb.edu](https://www.cs.ucsb.edu/sites/default/files/documents/2005-23.pdf)<br/>[wpi.edu](https://davis.wpi.edu/xmdv/docs/EDBT11-diyang.pdf) |
| Design a system that serves data from multiple data centers | [highscalability.com](https://highscalability.com/how-google-serves-data-from-multiple-datacenters/) |
| Design an online multiplayer card game | [indieflashblog.com](https://web.archive.org/web/20180929181117/http://www.indieflashblog.com/how-to-create-an-asynchronous-multiplayer-game.html)<br/>[buildnewgames.com](https://web.archive.org/web/20261128081437/http://buildnewgames.com/real-time-multiplayer/) |
| Design a garbage collection system | [stuffwithstuff.com](https://journal.stuffwithstuff.com/2013/12/08/babys-first-garbage-collector/)<br/>[washington.edu](https://web.archive.org/web/20211004090508/https://courses.cs.washington.edu/courses/csep521/07wi/prj/rick.pdf) |
| Design an API rate limiter | [stripe.com](https://stripe.com/blog/rate-limiters) |
| Design a stock exchange (like NASDAQ or Binance) | [youtube.com](https://www.youtube.com/watch?v=b1e4t2k2KJY)<br/>[around25.com](https://www.around25.com/blog/building-a-trading-engine-for-a-crypto-exchange)<br/>[bhomnick.net](https://bhomnick.net/building-a-simple-limit-order-in-go/) |
| Add a system design question | [Contribute](#contributing) |

### Real world architectures

> Articles on how real world systems are designed.

<p align="center">
  <img src="images/TcUo2fw.png" />
  <br/>
  <i><a href="https://www.infoq.com/presentations/Twitter-Timeline-Scalability">Source: Twitter timelines at scale</a></i>
</p>

**Don't focus on nitty-gritty details for the following articles, instead:**

* Identify shared principles, common technologies, and patterns within these articles
* Study what problems are solved by each component, where it works, where it doesn't
* Review the lessons learned

| Type | System | Reference(s) |
|---|---|---|
| Data processing | **MapReduce** - Distributed batch data processing from Google | [research.google.com](https://static.googleusercontent.com/media/research.google.com/zh-CN/us/archive/mapreduce-osdi04.pdf) |
| Data processing | **Spark** - Distributed batch and stream data processing (originated at UC Berkeley AMPLab) | [usenix.org](https://www.usenix.org/system/files/conference/nsdi12/nsdi12-final138.pdf)<br/>[slideshare.net](https://www.slideshare.net/AGrishchenko/apache-spark-architecture) |
| Data processing | **Storm** - Distributed real-time stream processing from Twitter | [slideshare.net](https://www.slideshare.net/previa/storm-16094009) |
| Data processing | **Flink** - Stateful distributed stream and batch processing | [apache.org](https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/overview/) |
| | | |
| Data store | **Bigtable** - Distributed wide-column store from Google | [harvard.edu](https://www.read.seas.harvard.edu/~kohler/class/cs239-w08/chang06bigtable.pdf) |
| Data store | **HBase** - Open-source wide-column store modeled on Bigtable | [apache.org](https://hbase.apache.org/book.html#arch.overview)<br/>[slideshare.net](https://www.slideshare.net/alexbaranau/intro-to-hbase) |
| Data store | **Cassandra** - Distributed wide-column store from Facebook (Bigtable data model + Dynamo ring replication) | [cornell.edu](https://www.cs.cornell.edu/projects/ladis2009/papers/lakshman-ladis2009.pdf)<br/>[slideshare.net](https://www.slideshare.net/planetcassandra/cassandra-introduction-features-30103666) |
| Data store | **Dynamo** - Leaderless, highly available key-value store from Amazon (2007 SOSP paper) | [harvard.edu](https://www.read.seas.harvard.edu/~kohler/class/cs239-w08/decandia07dynamo.pdf) |
| Data store | **DynamoDB** - Managed key-value and document database from AWS (Paxos-replicated leader-based partitions) | [usenix.org](https://www.usenix.org/system/files/atc22-elhemali.pdf) |
| Data store | **MongoDB** - Document-oriented database | [slideshare.net](https://www.slideshare.net/mdirolf/introduction-to-mongodb) |
| Data store | **Spanner** - Globally distributed, externally consistent SQL database (TrueTime) from Google | [research.google.com](https://static.googleusercontent.com/media/research.google.com/en//archive/spanner-osdi2012.pdf) |
| Data store | **Memcached** - Distributed in-memory key-value caching system | [memcached.org](https://docs.memcached.org/)<br/>[slideshare.net](https://www.slideshare.net/oemebamo/introduction-to-memcached) |
| Data store | **Redis** - In-memory data structure store used as cache, database, and message broker | [redis.io](https://redis.io/docs/latest/operate/oss_and_stack/management/scaling/)<br/>[slideshare.net](https://www.slideshare.net/dvirsky/introduction-to-redis) |
| Data store | **BigQuery (Dremel)** - Distributed column-oriented analytical query engine from Google | [research.google.com](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/36632.pdf) |
| | | |
| File system | **Google File System (GFS)** - Distributed file system from Google | [research.google.com](https://static.googleusercontent.com/media/research.google.com/zh-CN/us/archive/gfs-sosp2003.pdf) |
| File system | **Hadoop File System (HDFS)** - Open-source distributed file system modeled on GFS | [apache.org](https://hadoop.apache.org/docs/stable/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html) |
| | | |
| Misc | **Chubby** - Distributed lock and coordination service for loosely coupled systems from Google | [research.google.com](https://static.googleusercontent.com/media/research.google.com/en/us/archive/chubby-osdi06.pdf) |
| Misc | **Dapper** - Distributed systems tracing infrastructure from Google | [research.google.com](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/36356.pdf) |
| Misc | **Kafka** - Distributed event streaming platform and partitioned append-only commit log from LinkedIn | [apache.org](https://kafka.apache.org/documentation/#design)<br/>[slideshare.net](https://www.slideshare.net/mumrah/kafka-talk-tri-hug) |
| Misc | **ZooKeeper** - Centralized coordination service for configuration, naming, and synchronization | [usenix.org](https://www.usenix.org/legacy/event/atc10/tech/full_papers/Hunt.pdf)<br/>[slideshare.net](https://www.slideshare.net/sauravhaloi/introduction-to-apache-zookeeper) |
| Misc | **Raft** - Distributed consensus algorithm | [raft.github.io](https://raft.github.io/raft.pdf)<br/>[thesecretlivesofdata.com](https://thesecretlivesofdata.com/raft/) |
| | Add an architecture | [Contribute](#contributing) |

### Company architectures

| Company | Reference(s) |
|---|---|
| Amazon | [Amazon architecture](https://highscalability.com/amazon-architecture/) |
| Cinchcast | [Producing 1,500 hours of audio every day](https://highscalability.com/cinchcast-architecture-producing-1500-hours-of-audio-every-d/) |
| DataSift | [Realtime datamining At 120,000 tweets per second](https://highscalability.com/datasift-architecture-realtime-datamining-at-120000-tweets-p/) |
| Discord | [How Discord Stores Trillions of Messages](https://discord.com/blog/how-discord-stores-trillions-of-messages)<br/>[How Discord Scaled Elixir to 5,000,000 Concurrent Users](https://discord.com/blog/how-discord-scaled-elixir-to-5-000-000-concurrent-users) |
| Dropbox | [How we've scaled Dropbox](https://www.youtube.com/watch?v=PE4gwstWhmc) |
| ESPN | [Operating At 100,000 duh nuh nuhs per second](https://highscalability.com/espns-architecture-at-scale-operating-at-100000-duh-nuh-nuhs/) |
| Facebook | [Scaling memcached at Facebook](https://cs.uwaterloo.ca/~brecht/courses/854-Emerging-2014/readings/key-value/fb-memcached-nsdi-2013.pdf)<br/>[TAO: Facebook’s distributed data store for the social graph](https://cs.uwaterloo.ca/~brecht/courses/854-Emerging-2014/readings/data-store/tao-facebook-distributed-datastore-atc-2013.pdf)<br/>[Facebook’s photo storage](https://www.usenix.org/legacy/event/osdi10/tech/full_papers/Beaver.pdf)<br/>[How Facebook Live Streams To 800,000 Simultaneous Viewers](https://highscalability.com/how-facebook-live-streams-to-800000-simultaneous-viewers/) |
| Flickr | [Flickr architecture](https://highscalability.com/flickr-architecture/) |
| Google | [Google architecture](https://highscalability.com/google-architecture/) |
| Instagram | [14 million users, terabytes of photos](https://highscalability.com/instagram-architecture-14-million-users-terabytes-of-photos/)<br/>[What powers Instagram](https://instagram-engineering.tumblr.com/post/13649370142/what-powers-instagram-hundreds-of-instances) |
| Justin.tv | [Justin.Tv's live video broadcasting architecture](https://highscalability.com/justintvs-live-video-broadcasting-architecture/) |
| Mailbox | [From 0 to one million users in 6 weeks](https://highscalability.com/scaling-mailbox-from-0-to-one-million-users-in-6-weeks-and-1/) |
| Netflix | [A 360 Degree View Of The Entire Netflix Stack](https://highscalability.com/a-360-degree-view-of-the-entire-netflix-stack/)<br/>[Netflix: What Happens When You Press Play?](https://highscalability.com/netflix-what-happens-when-you-press-play/) |
| Notion | [Building and scaling Notion's data lake](https://www.notion.com/blog/building-and-scaling-notions-data-lake)<br/>[Herding elephants: Lessons learned from sharding Postgres at Notion](https://www.notion.com/blog/sharding-postgres-at-notion) |
| Pinterest | [From 0 To 10s of billions of page views a month](https://highscalability.com/scaling-pinterest-from-0-to-10s-of-billions-of-page-views-a/)<br/>[18 million visitors, 10x growth, 12 employees](https://highscalability.com/pinterest-architecture-update-18-million-visitors-10x-growth/)<br/>[Sharding Pinterest: How we scaled our MySQL fleet](https://medium.com/pinterest-engineering/sharding-pinterest-how-we-scaled-our-mysql-fleet-3f341e96ca6f) |
| Playfish | [50 million monthly users and growing](https://highscalability.com/playfishs-social-gaming-architecture-50-million-monthly-user/) |
| PlentyOfFish | [PlentyOfFish architecture](https://highscalability.com/plentyoffish-architecture/) |
| Salesforce | [How they handle 1.3 billion transactions a day](https://highscalability.com/salesforce-architecture-how-they-handle-13-billion-transacti/) |
| Stack Overflow | [Stack Overflow architecture](https://highscalability.com/stack-overflow-architecture/) |
| TripAdvisor | [40M visitors, 200M dynamic page views, 30TB data](https://highscalability.com/tripadvisor-architecture-40m-visitors-200m-dynamic-page-view/) |
| Tumblr | [15 billion page views a month](https://highscalability.com/tumblr-architecture-15-billion-page-views-a-month-and-harder/) |
| Twitter | [Making Twitter 10000 percent faster](https://highscalability.com/scaling-twitter-making-twitter-10000-percent-faster/)<br/>[Storing 250 million tweets a day using MySQL](https://highscalability.com/how-twitter-stores-250-million-tweets-a-day-using-mysql/)<br/>[150M active users, 300K QPS, a 22 MB/S firehose](https://highscalability.com/the-architecture-twitter-uses-to-deal-with-150m-active-users/)<br/>[Timelines at scale](https://www.infoq.com/presentations/Twitter-Timeline-Scalability)<br/>[Big and small data at Twitter](https://www.youtube.com/watch?v=5cKTP36HVgI)<br/>[Operations at Twitter: scaling beyond 100 million users](https://www.youtube.com/watch?v=z8LU0Cj6BOU)<br/>[How Twitter Handles 3,000 Images Per Second](https://highscalability.com/how-twitter-handles-3000-images-per-second/) |
| Uber | [How Uber scales their real-time market platform](https://highscalability.com/how-uber-scales-their-real-time-market-platform/)<br/>[Lessons Learned From Scaling Uber To 2000 Engineers, 1000 Services, And 8000 Git Repositories](https://highscalability.com/lessons-learned-from-scaling-uber-to-2000-engineers-1000-ser/) |
| WhatsApp | [The WhatsApp architecture Facebook bought for $19 billion](https://highscalability.com/the-whatsapp-architecture-facebook-bought-for-19-billion/) |
| YouTube | [YouTube scalability](https://www.youtube.com/watch?v=w5WVu624fY8)<br/>[YouTube architecture](https://highscalability.com/youtube-architecture/) |

### Company engineering blogs

> Architectures for companies you are interviewing with.
>
> Questions you encounter might be from the same domain.

* [Airbnb Engineering](https://medium.com/airbnb-engineering)
* [Atlassian Engineering](https://engineering.atlassian.com/)
* [AWS Blog](https://aws.amazon.com/blogs/aws/)
* [Bitly Engineering Blog](https://word.bitly.com/)
* [Box Blogs](https://blog.box.com/category/engineering)
* [Cloudera Developer Blog](https://www.cloudera.com/blog.html)
* [Cloudflare Blog](https://blog.cloudflare.com/)
* [DoorDash Engineering Blog](https://careersatdoordash.com/blog/)
* [Dropbox Tech Blog](https://dropbox.tech/)
* [eBay Tech Blog](https://innovation.ebayinc.com/stories/)
* [Engineering at Quora](https://www.quora.com/q/quoraengineering)
* [Etsy Code as Craft](https://www.etsy.com/codeascraft)
* [Evernote Tech Blog](https://web.archive.org/web/20180621202022/http://blog.evernote.com/tech/)
* [Facebook Engineering](https://engineering.fb.com/)
* [Flickr Code](https://code.flickr.net/)
* [Foursquare Developer Blog](https://foursquare.com/developer/blog/)
* [GitHub Engineering Blog](https://blog.github.com/engineering/)
* [Google Research Blog](https://research.google/blog/)
* [Groupon Engineering Blog](https://engineering.groupon.com/)
* [Heroku Engineering Blog](https://www.heroku.com/blog/category/engineering/)
* [High Scalability](https://highscalability.com/)
* [HubSpot Engineering Blog](https://hubspot.engineering/blog/)
* [Instagram Engineering](https://instagram-engineering.tumblr.com/)
* [Intel Software Blog](https://web.archive.org/web/20161028162913/https://software.intel.com/en-us/blogs/)
* [Jane Street Tech Blog](https://blog.janestreet.com/)
* [LinkedIn Engineering](https://engineering.linkedin.com/)
* [Microsoft Engineering](https://devblogs.microsoft.com/)
* [Microsoft Python Engineering](https://devblogs.microsoft.com/python/)
* [Netflix Tech Blog](https://netflixtechblog.com/)
* [PayPal Developer Blog](https://developer.paypal.com/community/blog/)
* [Pinterest Engineering Blog](https://medium.com/@Pinterest_Engineering)
* [Reddit Blog](https://redditinc.com/news)
* [Salesforce Engineering Blog](https://engineering.salesforce.com/)
* [Slack Engineering Blog](https://slack.engineering/)
* [Spotify Engineering](https://engineering.atspotify.com/)
* [Stripe Engineering Blog](https://stripe.dev/blog/topic/engineering)
* [Twilio Engineering Blog](https://www.twilio.com/en-us/blog)
* [Twitter Engineering](https://blog.twitter.com/engineering/)
* [Uber Engineering Blog](https://eng.uber.com/)
* [Yahoo Engineering Blog](https://yahooeng.tumblr.com/)
* [Yelp Engineering Blog](https://engineeringblog.yelp.com/)
* [Zynga Engineering Blog](https://www.zynga.com/blogs/engineering)

#### Source(s) and further reading

Looking to add a blog?  To avoid duplicating work, consider adding your company blog to the following repo:

* [kilimchoi/engineering-blogs](https://github.com/kilimchoi/engineering-blogs)

## Under development

Interested in adding a section or helping complete one in-progress?  [Contribute](#contributing)!

* Distributed batch and stream processing (MapReduce, Spark, Flink)
* Distributed coordination and consensus algorithms (Paxos, Raft, leases/fencing)
* Scatter-gather and tail-latency mitigation
* Observability at scale (metrics, structured logs, distributed tracing)

## Credits

Credits and sources are provided throughout this repo.

Special thanks to:

* [Hired in tech](https://www.hiredintech.com/system-design/the-system-design-process/)
* [Cracking the coding interview](https://www.amazon.com/dp/0984782850/)
* [High scalability](https://highscalability.com/)
* [checkcheckzz/system-design-interview](https://github.com/checkcheckzz/system-design-interview)
* [shashank88/system_design](https://github.com/shashank88/system_design)
* [mmcgrana/services-engineering](https://github.com/mmcgrana/services-engineering)
* [System design cheat sheet](https://gist.github.com/vasanthk/485d1c25737e8e72759f)
* [A distributed systems reading list](https://dancres.github.io/Pages/)
* [Cracking the system design interview](https://puncsky.github.io/blog/2016/02/14/crack-the-system-design-interview/)

## Contact info

Feel free to contact me to discuss any issues, questions, or comments.

My contact info can be found on my [GitHub page](https://github.com/donnemartin).

## License

*I am providing code and resources in this repository to you under an open source license.  Because this is my personal repository, the license you receive to my code and resources is from me and not my employer (Facebook).*

    Copyright 2017 Donne Martin

    Creative Commons Attribution 4.0 International License (CC BY 4.0)

    https://creativecommons.org/licenses/by/4.0/
