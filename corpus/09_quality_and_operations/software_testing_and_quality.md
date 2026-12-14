# Software Testing and Quality

| Field | Information |
|---|---|
| Category | Verification and maintenance |
| Areas | Applications, services, data processes and AI systems |
| Reference | Risk-based strategy; technology-based tools |
| Reviewed | November 4, 2026 |

## 1. Definition and characteristics

**A software test checks a system's behavior against an expected result or property**. Software quality also includes maintainability, security, and how well the system meets users' needs.

A **regression** is the loss of a valid behavior after making changes. Automation allows you to repeat checks, but its utility depends on detecting relevant failures and having correct expectations.

Tests provide evidence for decisions about the product and its risks. Evaluate the quality of the checks separately from their number, and account for the possibility of undetected defects.

## 2. Capabilities and role in a solution

Test levels cover different borders:

| Type | What's up? |
|---|---|
| dependency | A small operation with controlled dependencies. |
| Integration | Collaboration between components, services or storage. |
| Contract | Compatibility of operations and data exchanged. |
| Extreme to extreme | A representative tour of the complete system. |
| Performance or security | Properties under defined conditions and threats. |

The selection depends on the solution. An interface-free process does not need browser tests. A database application requires checking aspects that a storage simulation might not represent.

## 3. Selection criteria and limitations

These criteria are recommendations from the corpus:

- Prioritize critical rules, permissions, integrity and faults that would be costly.
- Use quick checks for insulated operations and integration tests for real borders.
- Book complete tours for important behaviors, avoiding unnecessary repetition.
- Measuring times and stability of the suite so that it can be used regularly.

** Coverage** measures which parts of the code are executed during testing; it does not prove that expectations are complete. A test **doble** replaces a dependency to control your behavior. Its excessive use can conceal real incompatibility.

## 4. Conventions and tools

References must be adjusted to language and interface:

- Python: unittest or [pytest](https://docs.pytest.org/en/stable/explanation/goodpractices.html).
- Navigator: tools like [Playwright](https://playwright.dev/docs/best-practices).
- API: contract checks and operations.
- Static analysis, format and revision of code as complementary controls.
- Test data, names and acceptance criteria defined by the team.

A **fixture** prepares test data or resources. You must maintain a known state and clean up the resources you create. The tools do not determine on their own what scenarios are relevant.

## 5. Best practices

These recommendations seek stable and useful evidence:

- Relate each check with a known requirement, risk or defect.
- Include limits, invalid entries and faulty dependencies.
- Keep tests independent of execution order and mutable shared data.
- Check observable behavior, not internal details without contractual value.
- Control time, randomness and external services when necessary.
- Avoid arbitrary waits on interfaces and use observable conditions.
- Investigate flaky tests and address their cause even when a rerun passes.

Playwright recommends checking visible results and independence between tests. These guidelines are applicable to browser tests, not an obligation to use that tool. [Best practices](https://playwright.dev/docs/best-practices).

## 6. Integration with data and models

The **valuation of a model** measures its data and criteria behavior. Complement the tests of the program that executes it.

Data used to adjust decisions and data reserved for estimating final results should be separated. The **information source** appears when information not legitimately available influences training or evaluation. [Common errors in scikit-learn](https://scikit-learn.org/stable/common_pitfalls.html).

In generation of text it is appropriate to evaluate criteria and properties, not always require literal coincidence. Cost limits, latency and quality must be identified separately and registered with versions and configuration.

## 7. Decisions for the technical design document

A **technical decision** must specify risks, test levels, tools, data, environments and acceptance criteria.

Execution, responsibility and evidence required to accept changes will also be established. Sources describe tool practices; the global strategy is a body recommendation that must be adapted to the system and its consequences of failure.
