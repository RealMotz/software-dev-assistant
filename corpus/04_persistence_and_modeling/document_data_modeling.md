# Document Data Modeling

| Field | Value |
|---|---|
| Category | Persistence and modeling |
| Areas | Semi-structured information, catalogues, applications and data processes |
| Reference | Principles of modeling; MongoDB as a reference for implementation |
| Reviewed | November 5, 2026 |

## 1. Definition and characteristics

Document data modeling is the design of data structures organized into documents with fields, nested objects, and collections. A database document is a data structure and may represent many kinds of information, including text or PDF files.

A flexible schema allows variations between documents, but it is still necessary to define types, mandatory fields, relationships and rules of evolution. The model must respond to the planned operations and the guarantees of the selected manager.

## 2. Capabilities and role in a solution

This modeling allows to represent entities with variable attributes, aggregates of information and hierarchical structures. It is applicable to heterogeneous catalogs, configurations, results of experiments, profiles or process logs.

The inlay consists of saving related information within the same document. The reference is to store an identifier that allows to locate another document. Their choice depends on joint access, growth, reuse and update frequency. MongoDB develops these criteria in its [modelling practices](https://www.mongodb.com/docs/manual/data-modeling/best-practices/).

## 3. Selection criteria and limitations

Document design works well when the nested structures reflect how the information is queried and updated. Relationships still exist, but the model changes how they are represented and maintained.

| Situation | Design orientation |
|---|---|
| Small data read and change together | Consider embedding |
| Information shared by many entities | Consider references |
| Lists with indefinite growth | Separate documents and control queries |
| Data copies to accelerate readings | Define Update and Tolerance to Outdating |

Extensive relationships, cross-entity constraints, and changing queries can favor a relational design. The lack of frequent joins is insufficient on its own to justify a document database.

## 4. Standards, conventions, and tools

The data contract must be explicit, although the manager admits heterogeneous structures. The usual references are:

- Consistent conventions for fields, identifiers and dates.
- JSON Schema or the management validation system.
- Versionado de schemas y migraciones documentales.
- Catalogue of representative indexes and queries.
- Retention, deletion and treatment policies for absent fields.

Specific implementation can only admit part of a standard or enter differences. The mechanism of [validation of MongoDB schemas](https://www.mongodb.com/docs/manual/core/schema-validation/) or other selected manager must be verified.

## 5. Best practices

The design should start with queries, writings and consistency rules, in addition to the structure of the domain. It is worth estimating sizes, cardinalities and growth; avoiding unlimited arrays; and justifying each duplication of information.

Atomicity means an operation either applies in full or has no effect. Its scope depends on the database management system. In MongoDB, writes to a single document are atomic. Multi-document transactions have their own costs and conditions. Check the guarantees for the specific database. [Transaction documentation](https://www.mongodb.com/docs/manual/core/transactions/).

## 6. Integration with other technologies

Applications can validate structures through libraries and models, but they must coordinate those rules with persistence validation. The format of an API does not have to match the stored document: separating both contracts facilitates changes and avoids exposing internal fields.

## 7. Decisions for the technical design document

The proposal should identify key documents, key fields, references, inlays, indexes and queries. It must justify the limits of each document and how the rules between entities are preserved. It will include expected growth, compatibility of versions, migration, duplication and consistency requirements, without assuming that flexibility means absence of design.
