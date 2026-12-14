# Web Security, Authentication, and Authorization

| Field | Information |
|---|---|
| Category | Application and service security |
| Areas | Web interfaces, APIs and access to information or processes |
| Reference | OWASP guides and protocols cited; review according to threats and environments |
| Reviewed | November 4, 2026 |

## 1. Definition and characteristics

**Application security protects an application's data, operations, and availability from unauthorized access or behavior**.

**Authentication** verifies a requester's identity. **Authorization** determines which operations they can perform on which resources. Check permissions on every protected operation, including requests from authenticated identities. [Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) and [authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), OWASP.

A **amenaza** is a situation capable of causing damage; a **control** is a measure to reduce its probability or impact. The selection of controls should be based on specific data, actors and operations.

## 2. Capabilities and role in a solution

Controls are distributed between application, infrastructure and identity providers.

| Need | Control to be valued |
|---|---|
| Identify people or services | Appropriate authentication mechanism. |
| Restricting data and operations | Permissions for recourse and action. |
| Protect communications | Transport and validation of connections. |
| Avoid abuse | Limits, follow-up and response to abnormal activity. |
| Diagnosing incidents | Useful records without secrets or unnecessary data. |

A model assistant or service also requires control of access to documents, results and resources for implementation. Hiding an option in the interface does not prevent invoking the operation directly.

## 3. Selection criteria and limitations

A **session** maintains the relationship between interactions and an authenticated identity. A **token** is a data used as a credential or representation of an access concession.

The choice between sessions, tokens or delegated identity depends on customers, infrastructure, revocation and exposure. JWT is a token format; it does not imply encryption of the content or replaces the validation of transmitter, recipient and validity.

**OAuth 2.0** allows authorization to be delegated. **OpenID Connect** adds an identity layer on OAuth 2.0. Their functions should not be confused. [Specification of OpenID Connect](https://openid.net/specs/openid-connect-core-1_0.html).

Multifactor authentication combines different identification factors. It must be assessed according to risk, especially in privileged accesses. No isolated mechanism eliminates all risks.

## 4. Standards, guidance, and conventions

References should be used according to their scope:

- OWASP authentication, authorization and security guides REST.
- OpenID Connect and OAuth when a delegated identity is adopted.
- OWASP password storage and session management guides.
- Project policy on permissions, secrets, logging, and retention.

The guides are technical recommendations; they do not in themselves constitute a certification or guarantee legal compliance.

## 5. Best practices

These measures must be at risk and verified:

- Deny by default and grant the necessary minimum permissions.
- Check access to each resource, even when your identifier is hard to guess.
- Store passwords using specific hash functions: transformations designed to make it difficult to retrieve entry. They must incorporate leap, a random value by password; not save clear text or use reversible encryption as usual mechanism. [OWASP Guide](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).
- Protect sessions, expiration and closing; configure cookies according to the context. [Session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html).
- Validate inputs and avoid incorporating external values directly into executable queries or content.
- Protect operations against forged requests when credentials are automatically sent by the browser.
- Keep secrets out of the code and test allowed and denied accesses.

## 6. Integration with other technologies

A **confidence frontier** separates components with different permissions or guarantees. Browser data, services and documents must be validated according to that border.

CORS controls certain accesses between origins in the browser; it does not authorize users. In document retrieval, permission filters must proceed from verified identity and apply before giving context to the model. [OWASP REST Security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html).

## 7. Decisions for the technical design document

A **technical decision** must identify actors, sensitive data, threats, authentication, permissions, sessions, secrets and audits.

Tests, responsibility and treatment of failures will be defined. Complex controls should not be prescribed without justifying their need, nor should they be omitted because the system is a prototype. Priorities are recommendations from the corpus based on linked references.
