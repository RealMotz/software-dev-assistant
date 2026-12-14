# Client–Server Architecture, Monoliths, and Microservices

| Field | Value |
|---|---|
| Category | Software architecture |
| Areas | Distributed applications, services and systems |
| Reference | Organization, communication and deployment units |
| Reviewed | November 5, 2026 |

## 1. Definition and characteristics

In client–server architecture, some components request capabilities and others provide them. A client can be a browser, a program, or an automated process.

A monolith is an application deployed as a main unit. A modular monolith maintains internal limits between features even though it is published jointly. Microservices are services with delimited responsibilities that can evolve and deploy independently.

These categories describe different aspects. A customer-server system can have a monolithic backend or several services; a monolith can have replicas and auxiliary processes.

## 2. Capabilities and role in a solution

The chosen organization conditions communication, data ownership, deployment and operation. It can be applied to interactive applications, processing platforms or model services.

| Organization | Advantage that you can contribute |
|---|---|
| Customer-server | Sharing capabilities and centralizing controls |
| Monolith | Simplify deployment and internal coordination |
| Modular monolith | Separate responsibilities without distributing |
| Microservices | Delimited capacity changes and resources |

These advantages depend on design and equipment. The [Microsoft microservice guide](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices) explains both the autonomy and the coordination costs distributed.

## 3. Selection criteria and limitations

A modular monolith is usually a reasonable option when a small team needs to iterate over a domain that still changes. This is a recommendation of the corpus, not a universal rule. It should be revised whether there are clear limits and independent deployment or escalation needs.

Microservices can fit with stand-alone equipment and differentiated capabilities, but add partial failures, remote communication, observability and consistency between services. Dividing by tables or creating numerous dependent services each other does not guarantee autonomy.

The volume of users does not determine the architecture alone. Charges, costs and containment points must be measured before features are distributed.

## 4. Standards, conventions, and tools

These architectures do not impose a language or a unique style guide. Relevant practices are:

- Functional limits and explicit responsibilities.
- Versioned communication contracts.
- Property and controlled access to data.
- Automation of deployment and testing.
- Registry of architectural decisions.
- Observability and management of system-compliant failures.

[Microsoft design principles](https://learn.microsoft.com/en-us/azure/architecture/guide/design-principles/) offer criteria for distributed systems. They must adapt to the context, without turning each recommendation into mandatory infrastructure.

## 5. Best practices

Design must separate responsibilities before separating processes. In a monolith it is appropriate to prevent indiscriminate dependencies between modules. In microservices, access to data from another service must respect contracts and property, avoiding a hidden link through shared tables.

Remote communication needs time limit and error management. Reintents should consider duplicates and not aggravate a fall. An operation that crosses services may require compensation or intermediate states; a global transaction should not be promised without justifying its mechanism.

## 6. Integration with other technologies

Python and Node.js can implement monolithic servers or independent services. Docker facilitates packaging, but does not convert an application into microservices. A queue can separate prolonged works from the petition cycle without compelling to redistribute the entire system.

Databases, APIs and monitoring tools are selected after responsibilities and guarantees are made.

## 7. Decisions for the technical design document

The proposal should describe components, deployment units, communications and data ownership. Justify the option by size of the equipment, pace of changes, load and availability. You should explain how bugs, transactions and evolution are managed, as well as what signals would motivate you to review architecture in the future.
