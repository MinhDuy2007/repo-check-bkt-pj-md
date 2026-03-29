# Prompt recipes for a smoother Codex workflow

## Default four-part prompt

Use this format for most implementation tasks.

```text
Goal:
[What should change?]

Context:
[Relevant files, folders, docs, examples, error messages, or constraints from the repo]

Constraints:
[Architecture rules, compatibility boundaries, style conventions, forbidden changes]

Done when:
[What must be true before this is complete? Include tests, review expectations, and output requirements]
```

## Plan-first prompt

```text
Read the relevant files and produce a short implementation plan before editing anything.
Call out unknowns, risks, validation steps, and the smallest safe change sequence.
Do not write code yet.
```

## Implementation prompt after planning

```text
Implement the approved plan.
Keep the change scoped.
Update tests and docs if behavior changes.
Run the relevant checks and summarize what passed.
```

## Review prompt

```text
Review these changes for correctness, regressions, missing tests, security issues, performance risks, and maintainability concerns.
List findings first, ordered by severity.
Keep the summary brief.
```

## Workflow hardening prompt

```text
Use the codex-workflow-bootstrap skill to harden this repository.
Inspect the repo first, then create or improve AGENTS.md, PLANS.md, code_review.md, and a .codex/config.toml.sample.
Preserve working conventions and leave TODO markers only where the repo does not reveal the answer.
```

## Subdirectory override prompt

```text
Create an AGENTS.override.md for [path].
Keep the root AGENTS.md intact.
Only add rules that are specific to this subtree, including local commands, edge cases, and constraints.
```
