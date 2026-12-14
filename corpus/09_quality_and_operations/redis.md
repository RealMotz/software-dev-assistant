# Redis

| Field | Value |
|---|---|
| Category | Quality, operation and auxiliary storage |
| Areas | Cache, temporary state, coordination, and messaging |
| Reference | Redis; capabilities according to version, configuration and client |
| Reviewed | November 5, 2026 |

## 1. Definition and characteristics

Redis stores and processes data structures mainly in memory and supports configurable persistence. Its data types include strings, hashes, lists, sets, and streams. See the [official data type catalog](https://redis.io/docs/latest/develop/data-types/).

A cache is a copy of information that allows you to accelerate accesses by avoiding repeating a query or calculation. Redis can play that role, but its uses are not limited to it. It should be defined if it retains rebuilt information or if it participates in the storage of states that cannot be lost.

## 2. Capabilities and role in a solution

Redis can reduce repeated readings, keep sessions, manage counters or support inter-component exchanges. Its incorporation requires a specific function.

| Need | Possible paper |
|---|---|
| Repeated queries or calculations | Results cache |
| Inter-agency shared status | Meetings or temporary information |
| Distribution of notifications | Publication and subscription |
| History of processed messages | Streams with consumption policies |

You can support AI applications, data processes and services. When saving model results it should be distinguished between reusable responses and results linked to identity, permissions or context.

## 3. Selection criteria and limitations

It should be considered when a measurement shows quick access benefits or there is a need for shared status. Introducing it adds a service, memory consumption, surveillance and recovery decisions. A simple application can work properly without external cache.

Cache data may be outdated. The expiration limits your life, but does not guarantee that you immediately reflect each change of origin. Displacement policies available can also eliminate information; they must be compatible with the intended use.

Redis should not be converted into main storage by accident. The durability depends on your configuration and the faults you intend to endure.

## 4. Standards, conventions, and tools

The project should establish operational and access conventions:

- Key names and separation between uses.
- Format and version of serialized values.
- Time of expiration and invalidation.
- Limits of memory and expulsion policies.
- Privileges, connection protection and credentials.
- Supported client libraries and connection management.

In the cache-aside pattern, the application checks the cache and fetches missing data from the source. The [official documentation](https://redis.io/docs/latest/develop/use-cases/cache-aside/) provides guidance on reads and invalidation. The application still needs to handle concurrency.

## 5. Best practices

The app should decide how it behaves if Redis is not available. When the cache is dispensable, access to the origin needs limits to avoid sudden overloading. Keys should include the context that determines the validity of the result and avoid crosses between users.

Persistence can use RDB snapshots or AOF records, with different costs and windows of loss. The recovery of the chosen configuration must be proved, according to the [Persistence documentation](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/).

## 6. Integration and messaging

Redis is used from Python, Node.js and numerous frameworks. It should be avoided to mix without planning an expelling cache with states whose loss is unacceptable.

Pub/Sub delivers messages to connected subscribers at most once. Lost messages cannot be recovered. Redis Streams supports patterns that retain messages and track consumption, which require explicit configuration and management. See [Redis Pub/Sub](https://redis.io/docs/latest/develop/use-cases/pub-sub/).

## 7. Decisions for the technical design document

The proposal must justify its function, data, sizes, expiration and tolerance to loss or outdating. It must set policies of memory, persistence, recovery and security. In messaging you will specify guarantees and treatment of duplicates; in cache, invalidation, measurement of profit and behavior against failures.
