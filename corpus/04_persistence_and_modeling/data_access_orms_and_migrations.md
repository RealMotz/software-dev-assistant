# Data Access, ORMs, and Migrations

| Field | Information |
|---|---|
| Category | Integration with persistence |
| Areas | Applications and processes with structured data |
| Reference | Documentation of the chosen engine, driver and library |
| Reviewed | November 4, 2026 |

## 1. Definition and characteristics

**Data access encompasses the operations a program uses to query or modify persistent information**. A driver connects to the database engine and passes queries, parameters, and results.

An **ORM, or object–relational mapper, links program objects to relational database structures**. It can generate queries and coordinate changes. Using it still requires an understanding of SQL, constraints, and transactions.

A **migration** is a versioned change of the schema or data. It allows to evolve an existing installation following a controlled order. [Django migrations](https://docs.djangoproject.com/en/5.2/topics/migrations/).

## 2. Capabilities and role in a solution

The access strategy determines how rules of application and storage are related.

| Option | Contribution and cost |
|---|---|
| Direct queries | Explicit control; requires consultation and transformation of results. |
| Query builder | Compose queries programmatically without necessarily adopting a full object model. |
| ORM | Reuse of maps and operations; you can hide costs if no queries are reviewed. |

These options can be combined with clear limits. An ORM does not guarantee complete portability between engines, and a direct consultation does not necessarily imply worse design.

## 3. Selection criteria and limitations

The following criteria are recommendations from the corpus:

- Consider the frequency of repetitive operations and the complexity of the queries.
- Check compatibility with the engine, its types and the matching model.
- Consider framework tools if they reduce integration and maintenance.
- Maintain direct access when providing necessary control and can be properly tested.

A **persistence session** coordinates operations and changes within a persistence library. It serves a different purpose from a user session. Match its lifecycle to the unit of work. SQLAlchemy, for example, uses one session per thread and one asynchronous session per task. [SQLAlchemy Sessions](https://docs.sqlalchemy.org/en/20/orm/session_basics.html).

## 4. Standards, conventions, and tools

References must cover data, code and evolution:

- Types, queries and transactions of the manager.
- Conventions of models, names and relationships.
- Supported access libraries, such as SQLAlchemy or Django ORM.
- Ordained and preserved migrations in version control.
- Policy of destructive changes and recovery.

Automatic migration generation tools propose changes; they do not understand all design intentions. Renamed and transformations may require intervention. [Limits of generation in Alembic](https://alembic.sqlalchemy.org/en/latest/autogenerate.html).

## 5. Best practices

These recommendations favour consistency and controlled evolution:

- Defining where the transactions begin and end.
- Parameterize values and validate any dynamic part of the query.
- Review generated queries and avoid repeated access for each registry.
- Close connections and do not share sessions between concurrent works without explicit support.
- Check migrations before applying them and test them on representative data.
- Separate complex schema changes and transformations when it facilitates control of faults.
- Prepare recovery or corrective progress; do not assume that any change can be undone without loss.

The **problem N+1** appears when an initial consultation causes another for each recovered element. It may require adjusting the relationship load, avoiding in turn bringing unnecessary information.

## 6. Integration with other technologies

A **repository** is an abstraction that brings together persistent operations relevant to the application. It can help separate rules and storage if you offer a useful border; it is not mandatory to wrap each call from the ORM.

Persistent models and API contracts may differ. It should be controlled which fields are exposed, how types are represented and how mistakes are managed. A storage failure should not communicate as a satisfactory operation.

## 7. Decisions for the technical design document

A **technical decision** must specify strategy, libraries, versions, connections, transactions, critical queries and migrations.

Define tests, how changes will be deployed, and how failures will be handled. The sources describe specific mechanisms. Use the corpus's criteria to justify the choice of ORMs, queries, or repositories based on the workload and team.
