# Nonfunctional Requirements and Technical Decisions

| Field | Information |
|---|---|
| Category | Technological selection and system quality |
| Areas | Applications, automations, data and AI systems |
| Reference | Quality criteria, service objectives and decision-making records |
| Reviewed | November 4, 2026 |

## 1. Definition and characteristics

**A nonfunctional requirement specifies a quality attribute or constraint under which a solution must operate**. It can cover performance, availability, security, accessibility, maintenance, cost, or the runtime environment.

A **technical decision** is a choice about how to build or operate the system. It should connect the needs to the alternatives and their consequences. An **architecture decision record (ADR)** documents the context, decision, and consequences of a significant choice. [AWS ADR process](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html).

Non-functional requirements do not replace functional requirements: knowing what the system should do is still necessary to choose technologies.

## 2. Capabilities and role in a solution

These requirements allow you to compare options with verifiable criteria, rather than selecting a set of technologies per custom.

| Dimension | What needs to be realized |
|---|---|
| Performance | Operation, volume, concurrency and acceptable time. |
| Availability and recovery | Admissible disruption and loss of tolerable data. |
| Security | Actors, resources and controls required. |
| Maintenance | Responsible, proof and foreseeable changes. |
| Cos | Resources, services and operational effort. |
| Accessibility | Users, interactions and check criteria. |
| Reproductibility | Data, versions, parameters and conditions of execution. |

The balance between quality, cost and operation appears in frames such as [Microsoft Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/pillars). Your categories can guide the analysis without compelling Azure to use.

## 3. Selection criteria and limitations

The requirements must express a need and the conditions under which it will be verified. Words such as "fast", "safe" or "scalable" are insufficient on their own.

A **service indicator** is an observed measure; a **service objective** sets the desired level for that measure. Population, period and form of calculation should be defined. [Google SRE Service Objectives](https://sre.google/sre-book/service-level-objectives/).

As an example of formulation, a maximum time may be agreed for a percentage of requests under a particular load. The figures must come from needs and tests; they should not be invented to complete the document.

In AI models, the time and cost of execution of predictive quality or usefulness of responses should be distinguished. An available infrastructure does not guarantee an appropriate model.

## 4. References and conventions

Conventions help to convert needs into acceptance criteria:

- Indicators and service objectives when there is an ongoing service.
- ADR for relevant and reviewable decisions.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) when web accessibility criteria are defined.
- Security guides applicable to the context.
- Appropriate metrics and assessment assemblies when models are involved.

Not all references are mandatory for all systems. It should be indicated what is adopted, its scope and how it will be checked.

## 5. Best practices

These corpus recommendations keep the selection provided:

- Separate obligations, preferences and recommendations.
- Identify who needs each requirement and what impact it would have to fail.
- Prioritize requirements before comparing products.
- Document alternatives and costs, including those of operation and learning.
- Prove the assumptions that may invalidate an election.
- Avoid services, databases or distributed architectures without a specific need.
- Register contradictions and outstanding issues rather than solve them with hidden assumptions.

A **design commitment** is a choice that improves one aspect at the expense of another. More redundancy can increase costs; greater accuracy can increase calculation time. The decision must make those consequences visible.

## 6. Integration with the technical design

**traceability** relates requirements, decisions and evidence. Each selected technology must justify what need it meets and how it will be integrated with others.

A requirement for local access, limited resources or confidentiality may condition models, storage and suppliers. Compatibility between components should be checked for specific versions and modes; an abstract comparison is not enough.

## 7. Decisions for the technical design document

The document must register requirements, priority, acceptance criteria, chosen alternative, justification, limitations and expected evidence.

If information is missing, what data is needed and what decision depends on it will be noted. The selection criteria for this sheet are synthesis of the corpus; the frames and standards cited are applied within their scope and do not replace the analysis of the problem.
