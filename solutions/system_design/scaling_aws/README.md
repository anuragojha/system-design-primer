# Design a system that scales to millions of users on AWS

*Note: This document links directly to relevant areas found in the [system design topics](../../../README.md#index-of-system-design-topics) to avoid duplication.  Refer to the linked content for general talking points, tradeoffs, and alternatives.*

## Step 1: Outline use cases and constraints

> Gather requirements and scope the problem.
> Ask questions to clarify use cases and constraints.
> Discuss assumptions.

Without an interviewer to address clarifying questions, we'll define some use cases and constraints.

### Use cases

Solving this problem takes an iterative approach of: 1) **Benchmark/Load Test**, 2) **Profile** for bottlenecks 3) address bottlenecks while evaluating alternatives and trade-offs, and 4) repeat, which is good pattern for evolving basic designs to scalable designs.

Unless you have a background in AWS or are applying for a position that requires AWS knowledge, AWS-specific details are not a requirement.  However, **much of the principles discussed in this exercise can apply more generally outside of the AWS ecosystem.**

#### We'll scope the problem to handle only the following use cases

* **User** makes a read or write request
    * **Service** does processing, stores user data, then returns the results
* **Service** needs to evolve from serving a small amount of users to millions of users
    * Discuss general scaling patterns as we evolve an architecture to handle a large number of users and requests
* **Service** has high availability

### Constraints and assumptions

#### State assumptions

* Traffic is not evenly distributed
* Need for relational data
* Scale from 1 user to tens of millions of users
    * Denote increase of users as:
        * Users+
        * Users++
        * Users+++
        * ...
    * 10 million users
    * 1 billion writes per month
    * 100 billion reads per month
    * 100:1 read to write ratio
    * 1 KB content per write

#### Calculate usage

**Clarify with your interviewer if you should run back-of-the-envelope usage calculations.**

* 1 TB of new content per month
    * 1 KB per write * 1 billion writes per month
    * 36 TB of new content in 3 years
    * Assume most writes are from new content instead of updates to existing ones
* ~200 GB of **Memory Cache** for hot monthly working set (assuming an 80/20 access distribution across 1 TB/month)
* 400 writes per second on average (~800-2,000 writes/second at 2x-5x peak; ~400 KB/s average ingress)
    * 1 billion writes per month * (400 requests per second / 1 billion requests per month)
* 40,000 reads per second on average (~80,000-200,000 reads/second at 2x-5x peak; ~40 MB/s or 320 Mbps average egress)
    * 100 billion reads per month * (400 requests per second / 1 billion requests per month)

Handy conversion guide:

* 2.5 million seconds per month
* 1 request per second = 2.5 million requests per month
* 40 requests per second = 100 million requests per month
* 400 requests per second = 1 billion requests per month

## Step 2: Create a high level design

> Outline a high level design with all important components.

![High level design of an AWS service](../../../images/B8LDKD7.png)

## Step 3: Design core components

> Dive into details for each core component.

### Use case: User makes a read or write request

#### Goals

* With only 1-2 users, you only need a basic setup
    * Single box for simplicity
    * Vertical scaling when needed
    * Monitor to determine bottlenecks

#### Start with a single box

* **Web server** on EC2
    * Storage for user data
    * [**MySQL Database**](../../../README.md#relational-database-management-system-rdbms)

Use **Vertical Scaling**:

* Simply choose a bigger box
* Keep an eye on metrics to determine how to scale up
    * Use basic monitoring to determine bottlenecks: CPU, memory, IO, network, etc
    * CloudWatch, top, nagios, statsd, graphite, etc
* Scaling vertically can get very expensive
* No redundancy/failover

*Trade-offs, alternatives, and additional details:*

* The alternative to **Vertical Scaling** is [**Horizontal scaling**](../../../README.md#horizontal-scaling)

#### Start with SQL, consider NoSQL

The constraints assume there is a need for relational data.  We can start off using a **MySQL Database** on the single box.

*Trade-offs, alternatives, and additional details:*

* See the [Relational database management system (RDBMS)](../../../README.md#relational-database-management-system-rdbms) section
* Discuss reasons to use [SQL or NoSQL](../../../README.md#sql-or-nosql)

#### Assign a public static IP

* Elastic IPs provide a static public IPv4 endpoint that persists across instance stop/start cycles
* Helps with single-region failover before adding a load balancer: you can rapidly remap the Elastic IP to a standby EC2 instance without waiting for DNS TTL propagation

#### Use a DNS

Add a **DNS** such as Route 53 to map the domain to the instance's public IP.

*Trade-offs, alternatives, and additional details:*

* See the [Domain name system](../../../README.md#domain-name-system) section

#### Secure the web server

* Open up only necessary ports using an EC2 **Security Group**
    * Allow the web server to respond to incoming requests on:
        * 80 for HTTP (ideally redirecting to 443)
        * 443 for HTTPS
        * 22 for SSH to only allowlisted admin IPs (or use AWS Systems Manager Session Manager without opening port 22)
    * Restrict outbound (egress) connections to only required destinations and ports (e.g., HTTPS 443 for OS updates, CloudWatch, and S3; database port once the database moves off-box)

*Trade-offs, alternatives, and additional details:*

* See the [Security](../../../README.md#security) section

## Step 4: Scale the design

> Identify and address bottlenecks, given the constraints.

### Users+

![Scaled design of an AWS service to lighten load on a single box and allow for independent scaling](../../../images/rrfjMXB.png)

#### Assumptions

Our user count is starting to pick up and the load is increasing on our single box.  Our **Benchmarks/Load Tests** and **Profiling** are pointing to the **MySQL Database** taking up more and more memory and CPU resources, while the user content is filling up disk space.

We've been able to address these issues with **Vertical Scaling** so far.  Unfortunately, this has become quite expensive and it doesn't allow for independent scaling of the **MySQL Database** and **Web Server**.

#### Goals

* Lighten load on the single box and allow for independent scaling
    * Store static content separately in an **Object Store**
    * Move the **MySQL Database** to a separate box
* Disadvantages
    * These changes would increase complexity and would require changes to the **Web Server** to point to the **Object Store** and the **MySQL Database**
    * Additional security measures must be taken to secure the new components
    * AWS costs could also increase, but should be weighed with the costs of managing similar systems on your own

#### Store static content separately

* Consider using a managed **Object Store** like S3 to store static content
    * Highly scalable and reliable
    * Server side encryption
* Move static content to S3
    * User files
    * JS
    * CSS
    * Images
    * Videos

#### Move the MySQL database to a separate box

* Consider using a service like RDS to manage the **MySQL Database**
    * Simple to administer, scale
    * Multiple availability zones
    * Encryption at rest

#### Secure the system

* Encrypt data in transit (TLS) and at rest (KMS)
* Use a Virtual Private Cloud (VPC)
    * Place public-facing entry points (the single **Web Server** now, and the **Load Balancer** in `Users++`) in public subnets
    * Place backend tiers (**MySQL** on RDS, and later **Web/Application Servers** and **Memory Cache**) in private subnets with no direct inbound internet access (using **VPC Endpoints** for S3 or a **NAT Gateway** when controlled outbound access is needed)
    * Restrict traffic between tiers using **Security Group** references (e.g., allow RDS port 3306 only from the Web/Application Server security group, and SSH/admin access only from allowlisted IPs)
* These same patterns should be implemented for new components in the remainder of the exercise

*Trade-offs, alternatives, and additional details:*

* See the [Security](../../../README.md#security) section

### Users++

![Scaled design of an AWS service to address web server scaling](../../../images/raoFTXM.png)

#### Assumptions

Our **Benchmarks/Load Tests** and **Profiling** show that our single **Web Server** bottlenecks during peak hours, resulting in slow responses and in some cases, downtime.  As the service matures, we'd also like to move towards higher availability and redundancy.

#### Goals

* The following goals attempt to address the scaling issues with the **Web Server**
    * Based on the **Benchmarks/Load Tests** and **Profiling**, you might only need to implement one or two of these techniques
* Use [**Horizontal Scaling**](../../../README.md#horizontal-scaling) to handle increasing loads and to address single points of failure
    * Add a [**Load Balancer**](../../../README.md#load-balancer) such as AWS Elastic Load Balancing (**Application Load Balancer (ALB)** for HTTP/HTTPS or **Network Load Balancer (NLB)** for TCP/TLS) or HAProxy
        * Managed ALB/NLB is highly available across multiple Availability Zones
        * If you are configuring your own **Load Balancer**, setting up multiple servers in [active-active](../../../README.md#active-active) or [active-passive](../../../README.md#active-passive) across multiple Availability Zones will improve availability
        * Terminate SSL/TLS on the **Load Balancer** (e.g., with **AWS Certificate Manager**) to reduce computational load on backend servers and to simplify certificate administration
    * Use multiple **Web Servers** spread out over multiple Availability Zones
    * Configure **MySQL** (e.g., **RDS Multi-AZ**) in synchronous standby [**Failover**](../../../README.md#fail-over) mode (labeled **SQL Write Master-Slave** in the diagram) across multiple Availability Zones to improve redundancy
* Separate out the **Web Servers** from the [**Application Servers**](../../../README.md#application-layer)
    * Scale and configure both layers independently
    * **Web Servers** can run as a [**Reverse Proxy**](../../../README.md#reverse-proxy-web-server)
    * For example, you can add **Application Servers** handling **Read APIs** while others handle **Write APIs**
* Move static (and some dynamic) content to a [**Content Delivery Network (CDN)**](../../../README.md#content-delivery-network) such as CloudFront to reduce load and latency

*Trade-offs, alternatives, and additional details:*

* See the linked content above for details

### Users+++

![Scaled design of an AWS service to address MySQL scaling](../../../images/OZCxJr0.png)

**Note:** **Internal Load Balancers** not shown to reduce clutter

#### Assumptions

Our **Benchmarks/Load Tests** and **Profiling** show that we are read-heavy (100:1 with writes) and our database is suffering from poor performance from the high read requests.

#### Goals

* The following goals attempt to address the scaling issues with the **MySQL Database**
    * Based on the **Benchmarks/Load Tests** and **Profiling**, you might only need to implement one or two of these techniques
* Move the following data to a [**Memory Cache**](../../../README.md#cache) such as **Amazon ElastiCache** (for Redis/Valkey or Memcached) to reduce load and latency:
    * Frequently accessed content from **MySQL**
        * First, verify **MySQL** memory tuning (such as the InnoDB buffer pool; note MySQL's legacy query cache was removed in MySQL 8.0) to see if that is sufficient before adding an external **Memory Cache**
    * Session data from the **Web Servers** and **Application Servers**
        * Both tiers become stateless, allowing for **Auto Scaling**
    * Reading 1 MB sequentially from memory takes about 250 microseconds, while reading from SSD takes 4x and from disk takes 80x longer.<sup><a href="../../../README.md#latency-numbers-every-programmer-should-know">1</a></sup>
* Add [**MySQL Read Replicas**](../../../README.md#leader-follower-replication) (up to 15 read replicas on **Amazon RDS for MySQL** or **Amazon Aurora**) to reduce read load on the primary
* Add more **Web Servers** and **Application Servers** (fronted by internal load balancers) to improve responsiveness

*Trade-offs, alternatives, and additional details:*

* See the linked content above for details

#### Add MySQL read replicas

* In addition to adding and scaling a **Memory Cache**, **MySQL Read Replicas** relieve read load on the primary (**SQL Write Master-Slave** in the diagram)
* Route database writes through **Write API** to the primary and database reads through **Read API** to **Memory Cache** and **SQL Read Replicas** (matching the diagram)
* Distribute read connections across **MySQL Read Replicas** (not pictured to reduce clutter) — for example, via an **Amazon Aurora** Reader Endpoint, **RDS Proxy** / ProxySQL, application-level replica pools, or an internal Network Load Balancer for self-managed MySQL
* Most services are read-heavy vs write-heavy

*Trade-offs, alternatives, and additional details:*

* See the [Relational database management system (RDBMS)](../../../README.md#relational-database-management-system-rdbms) section

### Users++++

![Scaled design of an AWS service with autoscaling added](../../../images/3X8nmdL.png)

#### Assumptions

Our **Benchmarks/Load Tests** and **Profiling** show that our traffic spikes during regular business hours in the U.S. and drops significantly when users leave the office.  We think we can cut costs by automatically spinning up and down servers based on actual load.  We're a small shop so we'd like to automate as much of the DevOps as possible for **Auto Scaling** and for general operations.

#### Goals

* Add **Auto Scaling** to provision capacity as needed
    * Keep up with traffic spikes
    * Reduce costs by terminating unused instances
* Automate DevOps and infrastructure
    * Infrastructure as Code (Terraform, AWS CloudFormation / CDK), pre-baked AMIs or containers (ECS / EKS), Ansible, Chef, Puppet, etc.
* Continue monitoring metrics to address bottlenecks
    * **Host level** - Review a single EC2 instance
    * **Aggregate level** - Review load balancer stats
    * **Log analysis** - CloudWatch, CloudTrail, Loggly, Splunk, Sumo
    * **External site performance** - Pingdom or New Relic
    * **Handle notifications and incidents** - PagerDuty
    * **Error Reporting** - Sentry

#### Add auto scaling

* Consider a managed service such as **Amazon EC2 Auto Scaling** (shown as `Autoscale` in the diagram)
    * Create one Auto Scaling group for the **Web Servers** and one for each **Application Server** type (**Write API**, **Read API**), spanning multiple Availability Zones
    * Set minimum, desired, and maximum instance counts
    * Trigger scale-out and scale-in policies using CloudWatch:
        * **Scheduled scaling** for predictable time-of-day load patterns, or
        * **Target tracking / step scaling** on metrics over a time period:
            * CPU utilization
            * Request count per target or latency
            * Network traffic
            * Custom metric (e.g., queue depth)
    * Disadvantages
        * Auto Scaling can introduce operational complexity
        * Instances take time to launch and pass health checks during sudden spikes (mitigated with pre-baked AMIs or containers), or to cool down when demand drops

### Users+++++

![Scaled design of a system that scales to millions of users on AWS](../../../images/jj3A5N8.png)

**Note:** **Auto Scaling** groups not shown to reduce clutter

#### Assumptions

As the service continues to grow towards the figures outlined in the constraints, we iteratively run **Benchmarks/Load Tests** and **Profiling** to uncover and address new bottlenecks.

#### Goals

We'll continue to address scaling issues due to the problem's constraints:

* If our **MySQL Database** grows too large (`1 TB/month`, `36 TB in 3 years`), we can keep hot recent records in OLTP storage (or use **Amazon Aurora**, whose cluster volume auto-scales up to 128 TiB), archive cold historical objects to **Amazon S3** (with lifecycle tiering to **S3 Glacier**), and offload heavy analytical/reporting queries to a columnar data warehouse such as **Amazon Redshift** (or **Amazon Athena** over S3)
* With 40,000 average read requests per second (and much higher peaks), read traffic for popular content can be absorbed by scaling the **Memory Cache**, which is also useful for uneven traffic distributions and spikes
    * High cache-miss rates during spikes or across a multi-terabyte long tail can still overload **SQL Read Replicas**, pointing to additional SQL scaling patterns
* While 400 average writes per second is modest for a single modern SQL primary, severe peak traffic spikes, heavy secondary-index maintenance, lock contention, or a multi-terabyte working set exceeding buffer-pool RAM can overwhelm a single **SQL Write Master-Slave**, pointing to additional scaling techniques

SQL scaling patterns include:

* [Federation](../../../README.md#federation)
* [Sharding](../../../README.md#sharding)
* [Denormalization](../../../README.md#denormalization)
* [SQL Tuning](../../../README.md#sql-tuning)

To further address high read and write throughput, we should also consider moving appropriate key-value or document workloads to a [**NoSQL Database**](../../../README.md#nosql) such as **Amazon DynamoDB**.

We can further separate out our [**Application Servers**](../../../README.md#application-layer) to allow for independent scaling.  Batch processes or computations that do not need to be done synchronously in real-time can be handled [**Asynchronously**](../../../README.md#asynchronism) via **Write API Async**, **Queues**, and **Workers**:

* For example, in a photo service, the photo upload and the thumbnail creation can be separated:
    * **Client** uploads photo
    * **Application Server** (**Write API Async**) puts a job in a **Queue** such as **Amazon SQS**
    * The **Worker Service** on EC2, containers, or **AWS Lambda** pulls work off the **Queue** then:
        * Creates a thumbnail
        * Updates a **Database** (such as **NoSQL**)
        * Stores the thumbnail in the **Object Store**

*Trade-offs, alternatives, and additional details:*

* See the linked content above for details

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
