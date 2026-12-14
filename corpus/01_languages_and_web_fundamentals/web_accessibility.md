# Web Accessibility

| Field | Information |
|---|---|
| Category | Quality and web interaction |
| Areas | Websites, applications, tools and web content |
| Reference | WCAG 2.2, WAI and ARIA practices; specific scope and level |
| Reviewed | November 5, 2026 |

## 1. Definition and characteristics

**Web accessibility is the ability of people, including people with disabilities, to perceive, understand, and use web content and features**. It concerns structure, interaction, content, and behavior as well as appearance.

**Assistive technologies** help people access content. Examples include screen readers and alternative input devices. An interface should expose information and actions in ways these tools can interpret.

The **WCAG** are W3C guidelines with verifiable criteria, organized around perceptible, operable, understandable and robust content. Its A, AA and AAA levels bring together compliance requirements. [WCAG 2.2](https://www.w3.org/TR/WCAG22/).

## 2. Capabilities and role in a solution

Accessibility introduces design and check criteria in any web interface, regardless of language or framework.

| Need | Aspect to be resolved |
|---|---|
| Access to information | Understandable structure and appropriate alternatives. |
| Operation | Controls that can be used through different input mechanisms. |
| Forms | Labels, instructions and interpretable errors. |
| Dynamic changes | States and results reported without disorienting users. |

These decisions also affect data panels, assistants and process execution tools. A correct answer can be unusable if you cannot locate, read or activate with the user's mechanisms.

## 3. Adoption criteria and limitations

The following criteria are recommendations from the corpus:

- Define requirements from design and check complete routes.
- Select libraries for their real behavior, not for a commercial accessibility label.
- Identify external content and components that limit expected compliance.
- Adjust user priorities and tasks, keeping explicit the goal in accordance.

A favorable result of an automatic tool does not credit for itself full accessibility. Human checks are needed and, where possible, participation of users with different needs. [Accessibility assessment, WAI](https://www.w3.org/WAI/test-evaluate/).

## 4. Standards, conventions, and tools

References have different scopes and should be used in a complementary manner:

- WCAG 2.2 and level of conformity selected.
- HTML semantics and native control behavior.
- WAI-ARIA and its practice guide for components that need it.
- Automatic tools, keyboard tests and assistance technologies selected.
- Conventions of content, messages and navigation of the project.

**ARIA is a set of roles, states and properties that communicate semantics to aid technologies**. It does not add single keyboard interaction or convert an element into a complete control. Native HTML should be preferred when it meets the need. [ARIA practices](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/).

## 5. Best practices

These recommendations make it possible to specify the design in observable behaviors:

- Maintain a hierarchy of understandable headers and control names.
- Associate tags, instructions and errors to the corresponding fields.
- Keep a logical order of navigation and a visible focus.
- Avoid communicating information only by color.
- Try expansion, different displays and variable length content.
- Offer appropriate alternatives for visual or sound information.
- Review dialogs, page changes and updates to avoid losing the user's position.

The **focus** identifies the element that receives the keyboard interaction. Manage it requires maintaining continuity and avoiding unexpected movements. Forms should facilitate detecting and correcting errors, as well as indicating that they exist. [WAI Form Tutorial](https://www.w3.org/WAI/tutorials/forms/).

## 6. Integration with other technologies

An accessible **component** combines semantics, behavior and presentation appropriate in its context. Using React, Vue or another framework does not guarantee those properties.

Interface, network states and messages should be coordinated in dynamic content. A generated conversation should keep structure, allow you to review answers and communicate changes without unnecessary continuous ads. Third-party libraries and content should be included in the evaluation of the intervening routes.

## 7. Decisions for the technical design document

A **technical decision** must fix version of the guidelines, level, scope, routes, components, tests and responsible.

Known limitations and evidence required to check improvements will also be recorded. It should not be confused to adopt a guide with proven conformity. Linked sources base criteria and methods; the selection of tools and priorities is a project decision.
