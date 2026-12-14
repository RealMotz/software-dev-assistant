# Issue tracker: Local Markdown

Issues and specs for this repo live as Markdown files in `.scratch/`.

## Conventions

- One feature per directory: `.scratch/<feature-slug>/`
- The spec is `.scratch/<feature-slug>/spec.md`.
- Implementation issues are separate files at
  `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01`.
- Record triage state in a `Status:` line near the top of each issue.
- Append conversation history under a `## Comments` heading.

## Publishing and fetching

When a skill says to publish to the issue tracker, create a file under
`.scratch/<feature-slug>/`, creating directories as needed. To fetch a
ticket, read its referenced file.

## Wayfinding operations

- Store the map at `.scratch/<effort>/map.md`.
- Store child tickets at `.scratch/<effort>/issues/NN-<slug>.md`.
- Record ticket type in a `Type:` line and `claimed` or `resolved` in
  a `Status:` line.
- Record dependencies in a `Blocked by: NN, NN` line. A ticket is
  unblocked when every listed ticket is resolved.
- Find the frontier by scanning for open, unblocked, unclaimed tickets;
  the lowest number wins.
- Claim a ticket by setting `Status: claimed` and saving before work.
- Resolve it by appending an `## Answer`, setting `Status: resolved`,
  and adding a summary and link to the map's Decisions-so-far.
