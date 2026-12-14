# Entity–Relationship Modeling and Relational Design

| Field | Information |
|---|---|
| Category | Data modeling |
| Areas | Structured information and relational persistence |
| Reference | Modeling principles; selected engine restrictions |
| Reviewed | November 4, 2026 |

## 1. Definition and characteristics

**Entity–relationship modeling is a technique for describing concepts in a domain, their properties, and the associations between them**. An entity represents an identifiable concept, an attribute describes a property, and a relationship expresses an association.

**cardinality** indicates how many instances can participate in a relationship. Optionality expresses whether such participation is necessary. Both must be defined to avoid interpreting a drawing ambiguously.

The **relative design** transforms those needs into tables, columns, keys and restrictions. A primary key identifies rows and a foreign key maintains references between tables. [Restrictions on a relational manager](https://www.postgresql.org/docs/current/ddl-constraints.html).

## 2. Capabilities and role in a solution

The model allows to discuss meaning and integrity before deciding queries or interfaces.

| Level | What defines |
|---|---|
| Conceptual | Entities, properties and relationships of the problem. |
| Logical | Tables, keys and rules of representation. |
| Physical | Types, indexes and decisions of the specific manager. |

It can be applied to application data, processes, experiments or results. It does not presuppose a sector or a web interface. The model should reflect real rules, not limited to copying screens or structures of an API.

## 3. Selection criteria and limitations

The following guidelines are criteria of the corpus:

- Use it when entities, relationships and integrity rules are relevant.
- Adjust the detail to the size of the system and the decisions to be made.
- Identify many-to-man relationships that need a board of association in relational design.
- Compare document representations when the structure and queries justify it.

**normalization** organizes relationships to reduce redundancy and modification anomalies. It does not simply consist of dividing tables: it depends on the rules that relate their attributes. [Microsoft's introduction to database normalization](https://learn.microsoft.com/en-us/office/troubleshoot/access/database-normalization-description).

**denormalization** introduces deliberate redundancies. It should only be adopted when there is a measured need and strategy to maintain consistent copies.

## 4. Conventions and tools

Conventions make the model interpretable and should not be confused with executable restrictions:

- Selected entity-relationship and symbol legend.
- Consistent names for entities, attributes and associations.
- Dictionary of data with meaning, units and allowed values.
- Criteria for identifiers, dates and optional data.
- Versioned diagram and schema implemented.

A drawn relationship does not guarantee integrity. It should be decided which rules will be expressed through database restrictions and which will require additional logic.

## 5. Best practices

These recommendations avoid visually clear but incomplete models:

- Defining each entity and distinguishing current historical data.
- Register cardinality and optionality at both ends of relationships.
- Avoid lists of concatenated values in a column to represent relationships.
- Identify rules of oneness in addition to the primary key.
- Define what happens when deleting or changing a reference.
- Review the model with representative operations and queries.
- Maintain correspondence between design and applied migrations.

The integrity mechanisms have limits and differences between engines. Some rules between several rows need additional design; it should not be assumed that any condition can be imposed with a simple restriction. [Restrictions and limits in PostgreSQL](https://www.postgresql.org/docs/current/ddl-constraints.html).

## 6. Integration with other technologies

A physical **schema** specifies the model in a manager. An ORM can represent part of that schema by means of objects, but it does not replace the relationship analysis or ensure its proper implementation.

APIs and input models can use structures other than tables. The transformation between representations must preserve identity, units and rules. Indices are chosen according to queries and costs; they are not equivalent to conceptual relationships.

## 7. Decisions for the technical design document

A **technical decision** must specify entities, relationships, keys, restrictions, history of changes and erasing rules.

Standardization, exceptions and correspondence with the manager will also be documented. The detail should allow to implement and check the integrity. Linked sources illustrate foundations and mechanisms; the specific structure comes from the requirements of the system.
