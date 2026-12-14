# Web Rendering Strategies

| Field | Information |
|---|---|
| Category | Presentation and web architecture |
| Areas | Websites, interfaces and web applications |
| Reference | General concepts; implementation dependent on the framework |
| Reviewed | November 5, 2026 |

## 1. Definition and characteristics

**Web rendering is the process of producing the content the browser displays to the user**. The rendering strategy determines where and when the content is generated and how it becomes interactive.

**Client-side rendering (CSR)** builds content using code run in the browser. **Server-side rendering (SSR)** generates HTML on the server when handling requests. **Static site generation (SSG)** prepares pages in advance, typically at build time. [Rendering concepts, web.dev](https://web.dev/articles/rendering-on-the-web).

**hydration** connects interactive logic with previously generated HTML. Showing a page and having all your operating controls are not necessarily the same time.

## 2. Capabilities and role in a solution

Strategies respond to different content and interaction needs.

| Strategy | Situation that may favor it |
|---|---|
| CSR | Frequent interaction with information obtained through services. |
| SSR | Content generated according to the request or user. |
| SSG | Information that can be prepared and distributed as files. |
| Hybrid | Routes or components with different requirements. |

This table is an orientation of the corpus, not an automatic selection rule. Angular and other frameworks allow us to combine modes; the capabilities and restrictions of the version used must be verified. [Angular Hybrid Rendering](https://angular.dev/guide/ssr).

## 3. Selection criteria and limitations

The decision should evaluate the complete route and not only the first visible content:

- Frequency of update and need for customization.
- Required interaction and amount of distributed JavaScript.
- User devices, networks and browsers.
- Available infrastructure and cost of execution.
- Initial access to content by people and consultation tools.

SSR can add work to the server and continue to need JavaScript on the customer. SSG requires a mechanism to renew content. CSR may delay information if it depends on several downloads. No mode guarantees on its own performance, accessibility or positioning in search engines.

## 4. Conventions and tools

The agreements must make explicit the strategy of each party:

- Classification of routes and components by mode.
- Policy on obtaining, temporary storage and data invalidation.
- Limits between server and browser code.
- Metrics of selected load and interaction.
- Initial navigation tests, subsequent navigation and errors.

The **cache** retains results to reuse them. **Invalidation** determines when they cease to be valid. Both decisions must contemplate updating and privacy; it is not enough to activate a framework option.

## 5. Best practices

These recommendations from the corpus allow us to compare alternatives with evidence:

- Measuring representative routes with devices and networks appropriate to the intended audience.
- Avoid distributing logic or data that only the server needs.
- Show understandable loading states and useful content where possible.
- Check coherence between initial HTML and subsequent interaction.
- Defining which data can be shared in cache and which depend on identity.
- Review keyboard navigation, focus and messages after dynamic changes.
- Avoid converting the entire application to a single mode without analyzing its parts.

A quick initial load can coexist with slow interactions. The analysis should consider both aspects and the consumption of resources.

## 6. Integration with other components and deployment

A **server component** executes its logic in the server environment according to the framework model. That classification should not be confused with which all HTML is dynamically generated in each request.

In Next.js, customer components can participate in the generation of the initial HTML and then acquire interactivity in the browser. The boundary of modules and the generation strategy are related but different decisions. [Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components).

Deployment must support the capabilities actually used. A static export does not automatically offer the functions that require server execution.

## 7. Decisions for the technical design document

A **technical decision** should indicate route mode, data access, cache, customization, JavaScript budget and hosting.

Metrics and tests will be defined to compare results. Sources provide specific concepts and mechanisms; selection criteria are recommendations from the corpus that need to be verified with the intended interface and load.
