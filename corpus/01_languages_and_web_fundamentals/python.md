# Python

| Field | Information |
|---|---|
| Category | Programming language |
| Areas | Applications, automation, data, and artificial intelligence |
| Reference | Python 3; check compatibility of the chosen version |
| Reviewed | November 4, 2026 |

## 1. Definition and characteristics

**Python is a high-level, general-purpose programming language** that lets you organize programs into functions, classes, and modules. A module is an importable unit of code, usually a `.py` file.

Python's main features include readable syntax, dynamic typing, a standard library, and an ecosystem of third-party packages. With dynamic typing, objects have types that are checked as operations run. [Official tutorial](https://docs.python.org/3.13/tutorial/).

The **rate scores** are indications about the expected data. They help document and analyze the code, but do not automatically validate the values during execution. [Type reference](https://docs.python.org/3/library/typing.html).

## 2. Capabilities and role in a solution

Python can implement independent components or coordinate other systems. Specialized capabilities often require additional libraries.

| Area | Possible role |
|---|---|
| Applications and services | Business rules, APIs, console tools and interfaces. |
| Automation | File processing and task coordination. |
| Data and science | Transformation, analysis, visualization and numerical calculation. |
| Machine learning | Data preparation, training, evaluation and inference with specialized frameworks. |
| Assistants | Integration of models, talks and document retrieval. |

Choosing Python does not determine the architecture, interface, database or AI model.

## 3. Selection criteria and limitations

The following criteria are the orientations of the corpus and must be contrasted with the requirements.

| Situation | Selection criterion |
|---|---|
| Appropriate libraries and experienced equipment | Python can facilitate development and maintenance. |
| Data integration, models and services | Evaluate compatibility, formats and cost of coordination. |
| Compute-intensive work | Measuring performance and evaluating optimized libraries and specialized resources. |
| Browser or restricted device execution | Check if you need another technology for that component. |
| Experiments and models | Registering environment, data and parameters; a seed does not guarantee complete reproducibility alone. |

Asynchronous **programming** organizes tasks to take advantage of waits, such as network calls. It does not accelerate for itself compute-intensive workloads. [Asyncio reference](https://docs.python.org/3.13/library/asyncio.html).

## 4. Standards, conventions, and tools

One **convention** is a development agreement. Applicable references include:

- Style: [PEP 8](https://peps.python.org/pep-0008/).
- Docstrings: [PEP 257](https://peps.python.org/pep-0257/).
- Annotations: Python type system.
- Analysis and format: [Ruff](https://docs.astral.sh/ruff/).
- Tests: [unittest](https://docs.python.org/3.13/library/unittest.html).

Style guides are not syntactic requirements. The tools, rules activated and exceptions are project decisions.

## 5. Best practices

The **good practices** are recommendations that reduce recurring problems. This corpus proposes:

- Separate responsibilities in functions and modules to facilitate testing and reuse.
- Validate inputs and manage specific errors to detect faults without hiding them.
- Declaring dependencies and configuration to rebuild the environment.
- Maintain credentials outside the code and records.
- Prove normal cases, limits and errors; evaluate separate models when they exist.
- Avoid adding frameworks to processes that can be solved with a simpler organization.

## 6. Integration with other technologies

**integration** coordinates components through data and responsibilities contracts. Python can be connected to interfaces, databases, scientific libraries and external services.

Formats, authentication, waiting times and error treatment should be defined. Heavy workloads must also be checked memory, CPU, GPU and data transfer cost. Compatibility depends on the versions and the environment, not just the language.

## 7. Decisions for the technical design document

One **technical decision** is an explicit choice on the solution. If Python is adopted, its responsibilities, version, libraries, organization, conventions, validation, testing and enforcement resources will be fulfilled. In experiments, traceability and reproduction criteria will be added.

The version must be contrasted with its [official support status](https://devguide.python.org/versions/). Decisions without sufficient evidence will be identified as pending. Linked sources substantiate the characteristics; selection criteria are recommendations from the corpus.
