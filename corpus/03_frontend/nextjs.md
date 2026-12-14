# Next.js

| Field | Information |
|---|---|
| Category | React-based web framework |
| Areas | Sites, interfaces and applications with server capabilities |
| Reference | App Router documentation; set Next.js, React and environment |
| Reviewed | November 5, 2026 |

## 1. Definition and characteristics

**Next.js is a React-based framework that integrates routing, rendering, and server capabilities for web applications**. This document covers the App Router. Check the differences before applying conventions from another routing system.

A **server component** runs logic on the server as part of the framework's rendering process. A **client component** supports interactions and browser APIs. The `use client` directive marks the boundary for client modules. Their initial HTML can still be generated on the server. [Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components).

## 2. Capabilities and role in a solution

Next.js can coordinate presentation and operations close to the interface.

| Need | Possible role |
|---|---|
| Navigation | Organize shared pages, routes and structures. |
| Contents | Generate static or requests-dependent representations. |
| Interaction | Combining visual components and React interactivity. |
| Integration | Check data and services from the server or browser. |

It can be connected to external APIs or incorporate certain server operations. This does not require concentrating training, long-lasting jobs or all the logic of the product within the web framework.

## 3. Selection criteria and limitations

The following guidelines are recommendations from the corpus:

- Consider it when using React and integrated rendering routes and strategies are needed.
- Consider static generation for ready content and server execution when there is a real need.
- Compare its complexity with a simpler React interface if those capabilities are not required.
- Check that the hosting supports the selected functions.

The cache, update and execution policy depends on the version and the APIs used. All queries should not be assumed to be stored or renewed automatically. The limits of the deployment provider also condition duration, memory and connections.

## 4. Standards, conventions, and tools

References must specify the chosen model:

- React rules and App Router conventions.
- JavaScript or TypeScript and analysis settings.
- Organizing routes and special files from Next.js.
- Borders between server and client modules.
- Conventions of data, errors, format and tests.

The framework provides mechanisms, but the authorization policy and the structure of the domain are still project decisions.

## 5. Best practices

These recommendations seek to preserve limits and control the cost of execution:

- Maintain interactivity in the components that really need it.
- Avoid sending secrets and internal data as properties or content to the browser.
- Check identity and permissions in each protected operation of the server.
- Declaring cache policy and invalidation for each important data.
- Separate presentation of rules and prolonged processing.
- Test service errors, loading states and post-load navigation.
- Measure the size of resources and the response of the interface.

Run code on the server protects your location, but does not avoid filtering a secret if included in the output sent to the client.

## 6. Integration and deployment

The static **export** generates distributable files without all server execution capabilities. A server deployment offers other functions and requires compatible operation. [deployment options](https://nextjs.org/docs/app/getting-started/deploying).

Next.js can use databases, identity providers and services of other languages. Connections, formats, errors and execution limits must be checked. For long jobs it is advisable to define an appropriate start, follow-up and recovery mechanism, without assuming that a web request will remain active until they are completed.

## 7. Decisions for the technical design document

A **technical decision** must justify Next.js and specify version, routes, rendering mode, borders, data, cache and hosting.

Identity, permissions, external services and tests will also be defined. Official sources describe capabilities; organizational criteria are recommendations from the corpus that must meet the requirements, without imposing a specific hosting provider.
