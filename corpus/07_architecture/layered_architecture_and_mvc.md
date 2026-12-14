# Layered Architecture and the MVC Pattern

| Field | Information |
|---|---|
| Category | Architecture and organization of the software |
| Areas | Applications, services and processes with various responsibilities |
| Reference | Principles of separation; terminology adaptable to the framework |
| Reviewed | November 4, 2026 |

## 1. Definition and characteristics

**Layered architecture groups software responsibilities and defines which dependencies are allowed between them**. A layer is a logical separation, and a deployment tier is a physical separation. Several layers can run within one process. [Microsoft's N-tier architecture guide](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/n-tier).

The **model–view–controller (MVC) pattern separates domain information and behavior, presentation, and interpretation of interactions**. The model represents relevant state and operations, which can include information outside the database. Implementations vary. [MVC overview](https://learn.microsoft.com/en-us/aspnet/core/mvc/overview).

Layers and MVC are not synonyms or exclusive alternatives. They can be combined if their responsibilities are clear.

## 2. Capabilities and role in a solution

Separation helps to modify and verify responsibility without relying on all the details of the system.

| Responsibility | Possible role |
|---|---|
| Entry or presentation | Receive requests, commands or interactions. |
| Implementation | Coordinate operations and their results. |
| Dominion | Express rules and concepts of the problem. |
| Infrastructure | Access files, databases or services. |

This table is a proposed organization, not a mandatory structure. A training process can separate coordination, data transformation and access to resources without needing views. MVC is relevant when there are interactions and presentations that should be distinguished.

## 3. Selection criteria and limitations

The following criteria are recommendations from the corpus:

- Adopt separations when reducing dependencies and providing predictable tests or changes.
- Keep a simpler organization in small scripts with clear responsibility.
- Avoid creating layers that only forward calls without providing a useful border.
- Do not convert each layer into a default service; the separation of deployment introduces additional communication and faults.

A modular **monolyte** is an application deployed as a unit and organized in modules with defined responsibilities. You can use layers or MVCs. Modularity does not require microservices or guarantees only independence between components.

## 4. Conventions and references

A **component contract** defines operations and data that one part offers to another. To document the architecture it is appropriate to declare:

- Responsibilities of each module or layer.
- Permitted and prohibited dependencies.
- Input, Output and Error Contracts.
- Location of transactional rules and limits.
- Terminology and framework conventions used.

There is no universal norm that imposes three layers, certain folder names or an identical location of all rules. Microsoft's references illustrate principles, do not force you to use your platform.

## 5. Best practices

These recommendations make conceptual separation into verifiable behaviour:

- Maintain important rules outside interface controls and transportation dependencies.
- Avoid cycles of dependencies that make modules inseparable.
- Centralize each rule without creating a general component that concentrates everything.
- Keep explicit operations that modify data or produce external effects.
- Test rules with controlled data and check integrations separately.
- Review whether each abstraction facilitates a change or a specific check.

An external **effect** is an observable modification outside a function, such as writing data or sending a request. Identifying it helps control errors and tests.

## 6. Integration with other technologies

The architecture establishes where frameworks, storage and models are located. A framework must take on concrete responsibilities, without automatically defining all borders.

The communication can be made through local calls or network contracts. The call address and the address of the code dependencies should be documented; they do not always match when using interfaces. Separating folders without controlling imports does not ensure a layered architecture.

## 7. Decisions for the technical design document

A **technical decision** should describe components, responsibilities, dependencies and deployment. You should also explain what MVC means in the chosen framework and what layers are necessary.

Checkable rules will be defined, for example which modules can access storage, and tests to verify the limits. Organizational proposals are synthesis of the corpus and should be justified by the complexity of the system, not by terminology preference.
