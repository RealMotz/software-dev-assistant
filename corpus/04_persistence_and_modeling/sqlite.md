# SQLite

| Field | Information |
|---|---|
| Category | Integrated SQL database engine |
| Areas | Local applications, tools and persistence with simple operation |
| Reference | Official documentation; check library and connection options |
| Reviewed | November 4, 2026 |

## 1. Definition and characteristics

**SQLite is an SQL database engine that runs inside an application's process and can store information in a local file**. In typical use, the application opens the database directly.

SQLite supports tables, queries, indexes, and transactions. Its architecture serves different needs from those of a client–server database system. It has production uses, and its suitability depends on the workload. [Appropriate uses of SQLite](https://www.sqlite.org/whentouse.html).

The SQL **dialecto** is the set of buildings supported by the engine. SQLite implements much of SQL and maintains particularities that must be verified when migrating from another system. [SQLite language](https://www.sqlite.org/lang.html).

## 2. Capabilities and role in a solution

SQLite can provide persistence without adding a separate service.

| Need | Possible role |
|---|---|
| Local application | Data and configuration queryable by SQL. |
| Analysis tool | Preparation and consultation of structured information. |
| Prototype | Validate operations with a reduced environment. |
| Data Process or AI | Metadata, executions and results of controlled scope. |

It can also be used behind a service when your requirements fit. What is relevant is the pattern of access and writing, not the label "web" or "local" alone.

## 3. Selection criteria and limitations

The following criteria combine the official guide with recommendations from the corpus:

- Consider it when the data is accessible from the application and a shared server is not required.
- Consider the simplicity of distribution, operation and recovery.
- Compare with customer-server managers if many processes need to write simultaneously.
- Avoid direct access to the same file from multiple machines using network file systems without analyzing your guarantees.

SQLite allows concurrent readers, but serializes writings on a database. Registration modes can improve the coexistence of readers and writers without turning it into a multi-writer simultaneous engine. [Concurrency criteria](https://www.sqlite.org/whentouse.html).

## 4. Standards, conventions, and tools

The references should collect the particularities of the engine:

- SQLite's SQL Dialecto.
- Conventions of names and migrations of the project.
- Type policy and use of STRICT tables if applicable.
- Activation and verification of foreign keys.
- Selected Controller, Settings and Copy Tools.

The STRICT **Tables** apply rules of more restrictive types than usual mode. [Strict tables](https://www.sqlite.org/stricttables.html). Foreign keys should be checked and enabled by connection according to the configuration; they should not be trusted to be activated by default. [Foreign keys](https://www.sqlite.org/foreignkeys.html).

## 5. Best practices

These recommendations promote integrity and recovery:

- Keep short transactions and manage waits or writing conflicts.
- Use parametric queries and verifiable restrictions.
- Register migrations and check differences with other engines.
- Protect the file through operating system permissions.
- Use a copying procedure consistent with database activity.
- Prove restorations and not assume that copying only one file during writings is enough.

The consistent **copy** represents a recoverable state of the data. SQLite provides online copying mechanisms; they must be selected according to the application and its controller. [Backup API](https://www.sqlite.org/backup.html).

## 6. Integration with other technologies

A **controller** allows you to use SQLite from the application language. An ORM can facilitate queries, but must respect engine capabilities and constraints.

Tests performed with SQLite do not automatically show that migrations, concurrency or types of another production manager work. If different engines are used, representative checks are required in both environments.

## 7. Decisions for the technical design document

A **technical decision** must specify location, version, access, concurrency, types, foreign keys, migrations and copies.

The limits that would motivate engine change and how data would be retained will be documented. Official references base capabilities; selection should be based on expected load and operation, not only on its initial ease.
