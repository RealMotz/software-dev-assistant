# Hexagonal Architecture

| Field | Value |
|---|---|
| Category | Software architecture |
| Areas | Applications with rules and multiple interfaces or integrations |
| Reference | Ports and adapters architecture |
| Reviewed | November 5, 2026 |

## 1. Definition and characteristics

Hexagonal architecture separates an application's capabilities from the external mechanisms used to access them. It is also called ports and adapters architecture.

A port is an interaction contract defined in terms of application. An adapter is an implementation that connects that contract with a specific technology or interface. The original proposal allows access to the application from different interfaces and to test it in isolation; hexagon does not require six components. See [Alistair Cockburn: Hexagonal Architecture](https://alistair.cockburn.us/hexagonal-architecture).

## 2. Capabilities and role in a solution

This architecture allows stable rules when switching interfaces, storage or suppliers. The same capacity can be used from an API, a command line or a programmed process.

| Element | Possible responsibility |
|---|---|
| Application number | Coordinate a case of use and apply your rules |
| Port of entry | Exhibit significant operation |
| Input adapter | Translate an external request to that operation |
| Output port | Describe a required collaboration |
| Output adapter | Access storage, messaging or services |

It can be applied to information management, scientific processing or systems with AI models. It does not force each part to be deployed separately.

## 3. Selection criteria and limitations

It should be considered when there are important rules, various substitute entries or integrations and a clear need for independent testing. It allows to contain dependencies, but does not convert any supplier into interchangeable effortlessly.

Its cost includes contracts, transformations and coordination between components. For short scripts or applications with little logic can introduce more work than it avoids. Separation must respond to real responsibilities and variations, not to create interfaces for each function.

## 4. Standards, conventions, and tools

Hexagonal architecture is a design orientation, not a standard that imposes folder names. The usual conventions are:

- Dependency inversion.
- Separation between application logic and infrastructure.
- Ports expressed through behavioral contracts.
- Injection of collaborators.
- Case tests for use and adapters.

The guide [AWS guide to hexagonal architecture](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/hexagonal-architecture.html) describes the separation and its implications. Code conventions must conform to the language and framework used.

## 5. Best practices

The core must express operations and rules without relying directly on HTTP, a supplier's schemas or details of a database. Adapters translate external formats and technical errors into compliant contracts for application.

Ports must be small and respond to real needs. Excessively generic abstraction can conceal necessary capabilities and hinder design. Transactional limits, authorization and errors must have explicit responsibility; the separation in folders does not resolve those decisions.

Tests with substitutes allow to check rules in isolation, but must be complemented by integration tests that verify the actual behavior of adapters.

## 6. Integration with other technologies

Web frameworks can act as input; an ORM, a model supplier or a messaging library can be part of output adapters. It is not necessary to reproduce the entire framework within a layer of its own.

This design can exist within a monolith or an independent service. The distribution of the system and the direction of the dependencies are different decisions.

## 7. Decisions for the technical design document

The proposal must identify rules that are desired to isolate, usage cases, ports, adapters and transaction limits. It must justify what planned changes offset the cost of separation and how contracts will be checked. It will also indicate which external dependencies are outside the core and what simplifications are consciously adopted.
