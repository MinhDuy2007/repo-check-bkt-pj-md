# Workflow checklist

Use this checklist after bootstrapping or refactoring a Codex workflow.

## Core files

- `AGENTS.md` exists at the right scope.
- `AGENTS.md` includes repo map, commands, constraints, and done criteria.
- `PLANS.md` exists for multi-step work.
- `code_review.md` exists for review consistency.
- `.codex/config.toml.sample` exists and has been reviewed before activation.

## Quality of guidance

- Commands match the real repo.
- Durable rules are not duplicated across prompts and docs.
- The file is short enough to stay accurate.
- Local overrides are pushed into `AGENTS.override.md` instead of cluttering the root file.

## Validation loop

- The workflow says which lint, test, build, or typecheck commands matter.
- "Done when" is explicit.
- Review behavior is explicit.
- Remaining assumptions are marked as `TODO` and easy to resolve.

## Skill health

- The skill description is specific enough for correct triggering.
- The skill stays focused on one job.
- Scripts are deterministic and safe to run in a repo.
- References are short, useful, and one level deep from `SKILL.md`.
