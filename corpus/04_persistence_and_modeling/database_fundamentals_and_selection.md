# Database Fundamentals and Selection

| Field | Information |
|---|---|
| Category | Persistence and technological selection |
| Areas | AI applications, services, data and systems |
| Reference | General principles; engine-dependent and version-dependent capabilities |
| Reviewed | November 4, 2026 |

## 1. Definition and characteristics

**A database is an organized collection of information**. A **database management system** is the software used to store and query that information and control access to it.

**Persistence** retains information beyond the lifetime of a process. The **data model** determines how that information is represented and related. Choosing a database management system and designing the model are separate decisions.

A **transaction** groups operations with defined guarantees. ACID stands for atomicity, consistency, isolation, and durability. The specific behavior depends on the engine and its configuration. Isolation determines how concurrent operations interact. [Isolation in PostgreSQL](https://www.postgresql.org/docs/current/transaction-iso.html).

## 2. Capabilities and role in a solution

Models respond to different needs and are not always exclusive categories.

| Model | Representation and usual function |
|---|---|
| Relative | Tables, relationships and restrictions; suitable for connected information and transactional operations. |
| Document | Nested documents let you group data that is queried together. |
| Key-value | Access through a key; useful for direct searches and certain temporary states. |
| Vectorial | Vectors and metadata; recovery by similarity. |

The same system can combine capabilities. Incorporating several managers adds synchronization and operation; there must be a specific need to justify it.

## 3. Selection criteria and limitations

The choice must begin with data and operations, not by the popularity of a product.

| Question | Implication |
|---|---|
| What queries and updates are frequent? | It guides model and indexes. |
| What relationships should remain valid? | Determine restrictions and mechanisms of integrity. |
| How much concurrency and growth are expected? | Provides deployment, connections and capacity. |
| What data loss or interruption is acceptable? | Define recovery and copies. |
| Do you need a shared server? | It allows to compare integrated motors and customer-server. |

SQLite can simplify local storage; its fit must be contrasted with the concurrency of writing and access mode. [Official SQLite Criteria](https://www.sqlite.org/whentouse.html).

Document flexibility does not eliminate design: MongoDB allows to define structure validations. [Modeling in MongoDB](https://www.mongodb.com/docs/manual/data-modeling/).

## 4. Standards, conventions, and tools

References should distinguish language, guarantees and own agreements:

- SQL for systems that implement it, with the particularities of each engine.
- Restrictions and transactions documented by the manager.
- Conventions of names, units, identifiers and dates.
- Migration or evolution of versioned schemas.
- Project policies for access, retention, and recovery.

There is no unique style guide valid for all data models.

## 5. Best practices

The following recommendations from the corpus reduce problems of integrity and operation:

- Design from queries, relationships and real rules.
- Define stable identifiers and verifiable restrictions.
- Validate inputs and use parameterized queries where appropriate.
- Adding indices according to measurements; they also consume space and increase writings.
- Try restorations as well as make copies.
- Apply minimum permissions and separate administrative credentials.
- Avoid duplicating data without defining your source and update mechanism.

A **indice** is an auxiliary structure for accelerating certain queries; it does not improve all operations.

## 6. Integration with other technologies

A **controller** is a library that allows you to communicate with the manager. A **ORM** relates persistent code objects and structures; it does not replace design or ensure efficient queries.

Integration must define connections, transactions, errors and formats. For training sets or large files, it should be evaluated if it is appropriate to store content in files or objects and retain only their metadata in the database.

## 7. Decisions for the technical design document

A ** technical decision** of persistence should identify data, model, manager, version, access, restrictions, indexes, recovery and expected growth.

If a local file or storage is enough, a server should not be imposed. Comparisons are synthesis of the corpus; specific guarantees must be verified in the documentation of the selected product and left pending when the requirements are lacking.
