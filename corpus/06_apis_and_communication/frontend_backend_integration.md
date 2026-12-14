# Frontend–Backend Integration

| Field | Information |
|---|---|
| Category | Interface communication and services |
| Areas | Web applications, panels and assistants with interface |
| Reference | HTTP, API contracts and browser policies |
| Reviewed | November 5, 2026 |

## 1. Definition and characteristics

The **frontend presents information and handles user interaction**. The **backend executes server-side operations, applies rules, and controls access to resources**.

Its **integration** defines how they exchange requests, results, identity and errors. They can be deployed together or separately and use different languages.

An API **contract** specifies operations, data and shared responses. It should include validations, errors and compatibility, in addition to the satisfactory case. The contract does not have to reproduce the tables or internal objects of the server.

## 2. Capabilities and role in a solution

Integration allows the use of server capabilities from an understandable interface.

| Need | Shared responsibility |
|---|---|
| Consult data | Request, filter, presentation and update. |
| Modify information | Validation, permissions, confirmation and errors. |
| Execute jobs | Home, identification, tracking and results. |
| Conversation | Sending messages and receiving answers or states. |

Interface validation improves the experience; the server must repeat the checks necessary for integrity and security. Hiding an option does not prevent invoking an operation. [OWASP REST security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html).

## 3. Design criteria and limitations

The following guidelines are recommendations from the corpus:

- Keep a simple integration when an application generates pages and processes your forms.
- Separate interface and API when there are customers, equipment or deployments that justify it.
- Defining which data should be updated and how often.
- Valuation of regular consultation or continuous communication according to the necessary latency and load.

A web **origin** combines a scheme, host, and port. CORS is a browser mechanism that controls access to certain responses across origins. User authentication and restrictions on non-browser clients require other controls. Configure CORS explicitly for credentialed requests and restrict which origins are allowed. [CORS guide](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS).

## 4. Standards, conventions, and tools

The agreements should make predictable requests and results:

- Semantics HTTP and OpenAPI contract if adopted.
- Data formats, dates, units and identifiers.
- Error responses, page and ordination.
- Authentication policy, cookies and allowed origins.
- Versioning and customer support.
- Contract testing tools and complete tours.

The choice of a client library does not replace these agreements. A type declared in TypeScript does not automatically check the data received.

## 5. Best practices

These recommendations reduce coordination failures:

- Show load states, absence of data and differentiated error.
- Preventing an old response from overwriting a more recent consultation.
- Defining cancellation, waiting times and restentents.
- Do not automatically repeat operations with effects without controlling duplicates.
- Keep private secrets on the server and limit information sent to the browser.
- Coordinate cache updates after modifying data.
- Test session expiration, disconnection and partial responses.

The **Fetch API** lets JavaScript make requests. An HTTP error response can still resolve the promise, so check the response status. Canceling the client's wait does not establish that the server stopped processing the operation. [Using Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch).

## 6. Identity, background jobs, and deployment

**Authorization** determines what actions an identity can perform on a resource. Apply it on the server for every protected operation. Where the browser sends credentials automatically, evaluate controls against forged requests.

An **asynchronous job** runs outside the immediate request–response cycle. It may require an identifier, a status, a result, and a recovery policy. The interface should distinguish job acceptance from successful completion.

The deployment must define public addresses, internal communication, encryption and configuration by environment. None of these aspects are deducted only from the interface framework.

## 7. Decisions for the technical design document

A **technical decision** must describe contracts, identity, limits, interface states, errors, update and compatibility.

Origins, credentials, long jobs and integration tests will be specified. Browser capabilities and controls are supported by linked sources; organizational preferences are recommendations from the corpus that must respond to actual requirements.
