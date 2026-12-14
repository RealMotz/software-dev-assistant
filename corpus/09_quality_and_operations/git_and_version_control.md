# Git and Version Control

| Field | Value |
|---|---|
| Category | Quality and operation |
| Areas | Collaborative development, documentation and configuration |
| Reference | Git and collaboration conventions of the project |
| Reviewed | November 5, 2026 |

## 1. Definition and characteristics

Version control manages the change history of a set of files. Git is a distributed system for maintaining that history, comparing versions, and coordinating changes. It can run locally without a hosting platform.

A commit is a record of a state of the project and its relationship with previous states. A branch is a reference that allows you to develop a line of changes. A remote repository is another repository with which information is exchanged. [official introduction to version control](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control) explains the distributed model.

## 2. Capabilities and role in a solution

Git allows you to relate modifications to decisions, review proposals and recover previous versions of registered files. It is useful for code, documentation, API contracts, migrations and certain configurations.

The hosting platform can add revision by means of integration, incidences and automation requests. These functions are not all part of Git. A repository preserves what has been recorded and distributed; it does not replace copies of databases, services or external files.

## 3. Selection criteria and limitations

Git usually fits when interested in a verifiable history and collaboration on files. The workflow must be adjusted to the equipment and the delivery rate; not all projects need numerous permanent branches.

Large binary files and bulky data sets require specialized storage and references from the repository. Introducing them without a strategy can hinder cloning and maintenance.

Automatic fusion combines textual changes, but does not show that the result is functionally correct. Two modifications can be integrated without visible conflicts and, even so, make a mistake.

## 4. Standards, conventions, and tools

Conventions should be explicit and proportionate to the project:

- Branch names and integration policy.
- Messages of commit clear and coherent changes.
- Review of automated proposals and checks.
- Labels to identify deliveries when applicable.
- File exclusion rules.

There is no single mandatory flow. The [documentation on record of changes](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository) describes the preparation area, which allows you to select which modifications are part of a commit. The team &apos; s standards complement that mechanism.

## 5. Best practices

The commits must group comprehensible changes and explain their intention. Before registering or integrating it is appropriate to review differences, detect accidental files and execute relevant checks. Small changes facilitate the revision, provided that they retain a logical unity.

The ignored files are those that Git leaves out of certain unregistered file discovery processes. Add a route to `.gitignore` does not delete a file already registered or delete its history; see the [gitignore manual](https://git-scm.com/docs/gitignore).

Secrets must be kept out of the repository. If a credential has been exposed, it must be revoked or broken; deleting the file does not invalidate existing copies. Shared history rewriting requires coordination because it affects the work of other people.

## 6. Integration with other technologies

Git can activate testing, construction and deployment processes using an automation platform. The commit identifier helps to relate an artifact published with its code.

In data projects and AI, the repository can register code and metadata that refer to data versions and models. To retain only the code can be insufficient to reproduce a result.

## 7. Decisions for the technical design document

The proposal should define hosting, permissions, change flow, review and integration requirements. You must identify what is version, what is excluded and where large devices are preserved. It will also be labeled, related to deployments and recovery of the repository, without confusing the latter with the full recovery of the application.
