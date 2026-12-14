# Dependencies, Configuration, and Environments

| Field | Value |
|---|---|
| Category | Quality and operation |
| Areas | Application development, data processing and AI |
| Reference | Reproducible management of tools, libraries, and configuration |
| Reviewed | November 5, 2026 |

## 1. Definition and characteristics

A dependency is an external component needed to develop or run a project. A direct dependency is declared explicitly, and a transitive dependency is required by another dependency. Configuration is the set of values that adapts the application's behavior to a particular context.

An environment is the combination of tools, versions, resources and configuration with which the software is executed. Distinguish development, testing and production allows access and resources to be adapted while maintaining sufficiently comparable conditions.

## 2. Capabilities and role in a solution

The management of dependencies and environments allows rebuilding facilities, diagnosing differences and updating components in a controlled manner. It is relevant for web services, automation tools, experimentation and model training.

A virtual environment of Python isolates packages from other Python environments; it does not itself constitute a security barrier against the operating system. The [Python Packaging virtual environment guide](https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/) describes its use to separate installations.

The reproducibility can also depend on the operating system, native libraries, hardware and external services. Data, models and parameters should be considered in AI in addition to the code.

## 3. Selection criteria and limitations

The mechanism must be adjusted to language and distribution mode. A small tool may need a simple configuration; a service deployed by several people requires greater version control and installation.

A block file records a specific resolution of dependencies. It does not amount to a list of permitted ranges or ensures that two platforms execute everything identically. In Node.js, [package-lock.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-lock-json/) allows the tree to be searched at npm.

Fixing versions reduces variations, but does not prevent vulnerabilities or eliminate the need for updating. Freezing the environment indefinitely can make it difficult to maintain.

## 4. Standards, conventions, and tools

The project should choose a coherent way of declaring, resolving and updating dependencies. Relevant references are:

- Metadata and official ecosystem formats used.
- Lock file when the tool and project require it.
- Semantic version when the provider adopts it.
- Separation between configuration and code.
- Management of secrets and privileges by environment.

The [semantic versioning](https://semver.org/) expresses conventions on changes to a public API through larger, smaller and patch versions. It does not guarantee that all libraries correctly apply it or replace the update tests.

## 5. Best practices

The installation must be able to be rebuilt from versioned files and a documented procedure. Declaring necessary dependencies, removing abandoned ones and reviewing updates with risk-sensitive tests.

The configuration must be validated when starting the service. Secret values require controlled storage and distribution; a `.env` file is a configuration option, not a confidentiality guarantee. Production credentials should not be reused in development or included in the repository.

Experiments that need repeatability should register data versions and models, parameters and conditions of execution. Fixing a seed can help, but does not guarantee determinism in all operations and platforms.

## 6. Integration with other technologies

Containers can package part of the environment, while integration automation checks installations and changes. Django, FastAPI, Flask or Node.js configurations must follow a common criterion of validation and access to secrets.

Versions of the controller, the data server and the client libraries must be supported; updating an isolated piece can affect the set.

## 7. Decisions for the technical design document

The proposal should set languages, compatible versions, dependencies tools, blockage, environments and configuration. It will include secret management, updates and reconstruction. In data processes or AI will further identify the artifacts and conditions to be conserved to reproduce results with the required degree of accuracy.
