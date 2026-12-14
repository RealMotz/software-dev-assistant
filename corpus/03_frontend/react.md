# React

| Field | Information |
|---|---|
| Category | Library for user interfaces |
| Areas | Interactive interfaces and data visualization |
| Reference | Official documentation; pin versions of React and its integrations |
| Reviewed | November 4, 2026 |

## 1. Definition and characteristics

**React is a JavaScript library for building user interfaces from components**. A component is a unit of the interface with its own logic and presentation.

**Props** are data a component receives. **State** is information the component maintains to represent changes. React lets you describe an interface from these data and update it when they change. JSX is a common way to express the visual structure in code. [Official introduction](https://react.dev/learn).

React does not incorporate in itself all the decisions of an application: navigation, access to data, authentication and deployment require design and, as appropriate, additional tools.

## 2. Capabilities and role in a solution

React can act as an interaction layer without determining the technologies of the rest of the system.

| Need | Contribution possible |
|---|---|
| Forms and editing | Reusable components and state update. |
| Panels and visualization | Submission of data from services. |
| Conversation | Message interface, loading states and results. |
| Process management | Monitoring of work and consultation of results. |

A React interface can be connected to services written in Python, JavaScript or other languages. It does not train models or replace the logic of the server by representing its results.

## 3. Selection criteria and limitations

The following criteria are recommendations from the corpus, not React requirements.

- Consider it when the interface has frequent interaction and reusable components.
- Compare the benefit with HTML and templates for simple pages with little interaction.
- Value team experience and cost of maintaining dependencies.
- Define the rendering strategy, i.e. where and when the initial representation of the interface is generated.

The rendering of the client, server or during construction requires different infrastructure decisions. React does not guarantee only accessibility, search engine positioning or good performance. For processes without graphical interface, it may not provide value.

## 4. Standards, conventions, and tools

The React **reglas** establish conditions of use that affect correction; the format conventions are separate agreements. References:

- [Rules of React](https://react.dev/reference/rules).
- Hooks rules and official complement of ESLint.
- JavaScript or TypeScript Conventions adopted.
- Consistent format, for example by Prettier.
- Accessibility requirements selected for the interface.

A **Hook** is a function that allows you to use React capabilities from components or from other Hooks. The specific rules of each API and version must be respected.

## 5. Best practices

The following practices combine official rules with organizational recommendations.

- Keep the render without side effects and do not modify directly props or status, according to React rules.
- Avoid storing several copies of the same data without defining the valid reference.
- Separate presentation, access to services and transformations when it facilitates checking each part.
- Show load, error, and absence of results.
- Check keyboard navigation, tags and forms behavior.
- Measure before adding optimisations that compute the code.

The purity of rendering and state handling are documented in [Official rules](https://react.dev/reference/rules).

## 6. Integration with other technologies

A communication **contract** defines data and operations shared with the server. How these data are obtained, updated and presented should be established.

The server must validate inputs and permissions even if the interface already checks them. Private credentials should not be included in the code sent to the browser. Integration should include network errors, cancellations and concurrent updates.

## 7. Decisions for the technical design document

A **technical decision** on React must justify the need for interaction and specify language, rendering strategy, navigation, state, communication, accessibility and testing.

Additional libraries, versions and responsibilities of the server will also be identified. These decisions should not be automatically inferred from the React name. The linked rules are official references; the criteria of choice are synthesis of the corpus.
