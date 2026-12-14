# HTML and CSS

| Field | Information |
|---|---|
| Category | Marking and presentation languages |
| Areas | Documents and web interfaces |
| Reference | HTML Living Standard and CSS modules; check browsers |
| Reviewed | November 4, 2026 |

## 1. Definition and characteristics

**HTML is a markup language that describes the structure and meaning of web content**. Its elements represent headings, paragraphs, links, forms, and other parts of a document. [HTML Standard](https://html.spec.whatwg.org/multipage/).

**CSS defines how documents are presented**, including layout, typography, color, and spacing. The cascade determines which declarations apply when multiple rules compete. [W3C CSS reference](https://www.w3.org/Style/CSS/Overview.en.html).

HTML and CSS do not substitute a programming language for business rules. They provide structure and presentation, even if they can be used together with templates or components that generate the document.

## 2. Capabilities and role in a solution

These technologies form the basis of many interfaces, regardless of server language.

| Need | Behavior |
|---|---|
| Information | Documents, instructions and structured results. |
| Basic interaction | Forms and controls with native behavior. |
| Presentation | Distribution and visual consistency. |
| Different screens | Adaptation of content to available space. |

The adaptable **design** adjusts the layout to the characteristics of the device and the content. It is not only about reducing sizes: it should keep reading, navigation and operability. [Adaptable design in MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design).

## 3. Selection criteria and limitations

The following criteria are recommendations from the corpus:

- Use HTML and CSS when the output should be consulted or operated in a browser.
- Consider static pages or templates when the interaction does not require a component framework.
- Incorporate JavaScript when additional behaviors are needed, without replacing native controls unnecessaryly.
- Do not add a web interface to processes that only need automatic execution or console.

Visual presentation does not guarantee accessibility. A page can be viewed correctly and difficult to use with keyboard or assistive technologies. Nor should it be assumed that all browsers support any recent CSS property.

## 4. Standards, conventions, and tools

References separate requirements from the platform and organisational agreements:

- HTML Living Standard of WHATWG.
- W3C CSS modules and levels.
- WCAG 2.2 as accessibility reference when adopted.
- Validate HTML markup and analyze CSS using the selected tools.
- Conventions of names and organization of styles defined by the team.

A class convention is not a rule of the browser. The guides of a visual framework also do not replace HTML semantics. [Content structure guide](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content).

## 5. Best practices

These recommendations favor understandable and maintainable interfaces:

- Choose elements for their meaning and not just for their appearance.
- Associate tags with controls and maintain a coherent header hierarchy.
- Keep the focus and interaction states visible.
- Avoid relying solely on color to communicate information.
- Test long texts, enlargement, different widths and keyboard navigation.
- Reuse spacing, color and typography decisions without adding contradictory rules.
- Avoid rigid distributions that hide content when it changes its size.

These guidelines complement, but do not replace, a full product accessibility evaluation.

## 6. Integration with other technologies

A **plant** combines a predefined structure with data to generate content. HTML and CSS can be produced from a server or from interface libraries.

Integration must control the treatment of external content. Escape text prevents interpreting as a mark; allowing HTML requires a specific policy. Forms need validation on the server when they send protected operations or data, although the browser already checks out some fields.

## 7. Decisions for the technical design document

A **technical decision** must define page generation, browsers, adaptable design, style organization and accessibility requirements.

Additional components, visual tests and external content treatment will also be decided. Linked sources establish features of the platform; the choice of visual libraries and conventions is a project decision justified by their needs.
