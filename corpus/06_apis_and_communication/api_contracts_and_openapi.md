# API Contracts and OpenAPI

| Field | Value |
|---|---|
| Category | APIs and communication |
| Areas | Integration of applications, services and tools |
| Reference | OpenAPI; tool-compatible specification version |
| Reviewed | November 5, 2026 |

## 1. Definition and characteristics

An API contract describes the operations and exchange rules that a service offers its consumers. It defines inputs, outputs, errors, authentication, and expected behavior. Consumers and providers can coordinate their implementations independently of each other's internal details.

OpenAPI is a specification to describe HTTP APIs by means of a tool-processable document, usually in YAML or JSON. It can represent routes, operations, parameters, schemas and security requirements. The [Official specification](https://spec.openapis.org/oas/v3.2.1.html) establishes its structure; describing a requirement does not amount to implementing it or checking it automatically.

## 2. Capabilities and role in a solution

The contract serves as a shared reference between those who develop and consume a service. It is applicable to web interfaces, mobile applications, data processes, inference services and external systems.

The tools can generate documentation, customers, test servers and validations from OpenAPI. These results reduce repetitive work, but require review. A generated customer does not demonstrate that the server respects business rules or that all error cases are covered.

## 3. Selection criteria and limitations

OpenAPI is particularly useful when several consumers need a verifiable description of an HTTP API. It can be drafted before the service is implemented or generated from its code; in both approaches it must be avoided that documentation and implementation differ.

It does not replace the explanation of processes, detailed permissions, transactional guarantees or architectural decisions. Asynchronous exchanges and message protocols may require additional contracts. Nor is it enough to declare types: it matters what each field means and when it can change.

## 4. Standards, conventions, and tools

The project should fix the references it will apply and check its compatibility:

- Specific version of OpenAPI and compatible tools.
- Semantics HTTP, according to RFC 9110.
- JSON Schema and dialect admitted as appropriate.
- Error format, for example Problem Details, RFC 9457.
- Conventions of names, operating identifiers and versioning.

JSON Schema is a vocabulary to describe and validate JSON structures. Its relationship with OpenAPI depends on the version and dialect used; see the [Official introduction to JSON Schema](https://json-schema.org/overview/what-is-jsonschema). No rules should be moved between versions without checking them.

## 5. Best practices

The contract must document obligatory fields, absence of values, limits, pages, filters and relevant error responses. In prolonged work it is worth distinguishing the acceptance of a request for the completion of the process. Examples of documentation should avoid personal data and actual credentials.

Compatibility should be evaluated from consumers. Eliminating a field, making it mandatory or changing its meaning can break an integration; even adding values to an enumeration can affect strict customers. Changes should be reviewed and actual behaviour checked through contract tests.

## 6. Integration with other technologies

Frameworks such as FastAPI or Django and Node.js tools can produce or use OpenAPI descriptions. TypeScript interfaces can take advantage of generated customers, but static types do not validate only data received during execution.

The authentication declared must correspond to the controls of the service. Authorization on each resource requires specific implementation and tests, although it cannot be fully expressed in the document.

## 7. Decisions for the technical design document

The proposal should identify consumers, operations, schemas, errors and identity mechanisms. It will also set OpenAPI version, main source of the contract, publication, validation and change policy. The generation of customers or documentation will be justified according to the number of integrations and the need to maintain them coherent.
