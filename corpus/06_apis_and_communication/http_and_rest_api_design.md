# HTTP and REST API Design

| Field | Information |
|---|---|
| Category | APIs and communication |
| Areas | Services, applications and process integration |
| Reference | HTTP: RFC 9110; PATCH: RFC 5789; errors: RFC 9457 |
| Reviewed | November 4, 2026 |

## 1. Definition and characteristics

**HTTP is a communication protocol based on requests and responses**. An **HTTP API** exposes operations to other components over that protocol. An **endpoint** combines an address with a supported operation.

**REST is an architectural style for distributed systems** whose constraints include client–server separation, stateless requests, caching, and a uniform interface. Returning JSON is insufficient to establish that an API follows all the REST constraints. [Fielding's definition](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm).

A **resource** is an identifiable entity; its representation is the data exchanged on it. A stateless request must provide the necessary information to process it, without relying on a session conversation stored by the server.

## 2. Capabilities and role in a solution

An API allows you to connect interfaces, automations, data services and models without sharing programming language.

| Method | General semantics |
|---|---|
| EGGGG | Request a representation without asking to modify the resource. |
| POST | Request a processing defined by the resource. |
| PUT | Create or replace the state of the resource identified. |
| PATCH | Apply partial modifications according to a defined format. |
| DELETE | Request to withdraw the association of the resource with its address. |

**idempotence** means that repeating an operation has the same expected effect to perform it once. It does not require identical responses. PUT and DELETE are idempotents by definition; POST and PATCH are not necessarily. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) and [RFC 5789](https://www.rfc-editor.org/rfc/rfc5789.html).

## 3. Selection criteria and limitations

The following criteria are recommendations from the corpus:

- Using an API when separate components need an access contract.
- Value HTTP for request interactions and response with widely supported tools.
- Compare other mechanisms if you require continuous communication, events or specialized transfer.
- Avoid a network separation when a local call is sufficient.

A long-running job can be represented as a resource whose status clients can query. Evaluate timeouts and failure recovery before keeping a request open for an extended period.

## 4. Standards and conventions

References have different scope: protocol rules must be respected; design agreements are documented as decisions.

- Semantics HTTP: RFC 9110.
- Partial updates: RFC 5789.
- Structured errors: [Problem Details, RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html).
- Description of the contract: [OpenAPI](https://spec.openapis.org/oas/latest.html).
- Conventions of routes, pages, filters and evolution: own of the project.

OpenAPI describes operations and schemas. Validation, security, and full REST compliance depend on the implementation.

## 5. Best practices

These recommendations allow customers to understand and use the contract:

- Consistently appoint resources and document unobvious operations.
- Validate inputs and limit the size, frequency, and cost of requests.
- Distinguish customer and server errors with consistent responses.
- Document pageing, ordination and behavior to empty lists.
- Design reintents to avoid duplicate effects in sensitive operations.
- Planning compatibility when changing fields or operations.
- Avoid revealing internal traces or secrets in error messages.

Problem Details allows you to communicate machine-readable errors without inventing a completely new format. Its use must be consistent with the requirements of the contract. [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html).

## 6. Integration and security

**authorization** determines whether an applicant can perform an operation on a resource. It must be checked in the service, even if the client or the interface have validated permissions.

Integration must define transport encryption, authentication, errors and limits. CORS is a browser mechanism to control certain accesses between origins; it does not replace authorization. [API Security, OWASP](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html).

## 7. Decisions for the technical design document

A **technical decision** must identify consumers, resources, methods, schemas, errors, permissions and compatibility.

Limits, re-entry, documentation and proof of contract will also be specified. REST is an architectural option: components that do not need an API should not be required. Selection criteria are recommendations from the corpus supported by the linked standards.
