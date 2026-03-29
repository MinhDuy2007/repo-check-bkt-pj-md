---
name: codex-workflow-bootstrap
description: bootstrap and harden codex workflows for repositories, teams, and personal setups. use when you need to create or improve AGENTS.md, AGENTS.override.md, PLANS.md, code_review.md, .codex/config.toml samples, repo-scoped skills, or prompt templates so codex plans first, follows repo conventions, runs the right checks, and reviews changes consistently across the cli, ide extension, or codex app.
---

# Codex Workflow Bootstrap

## Overview

Use this skill to set up a repeatable Codex workflow that reduces prompt drift and makes planning, implementation, validation, and review more consistent.

Use `scripts/bootstrap_codex_workflow.py` when the user wants files scaffolded. Use `scripts/validate_codex_workflow.py` after scaffolding or after manual edits. Use the files in `references/` when the user wants guidance without writing files.

## Workflow decision tree

1. Inspect the repository before writing anything. Detect the package manager, build system, test commands, key directories, and any existing `AGENTS.md`, `.codex/config.toml`, `PLANS.md`, or review guides.
2. If the repository has no Codex workflow files yet, run the bootstrap script and then tailor the generated files to the real repo.
3. If the repository already has workflow files, preserve the working parts, tighten ambiguous rules, add missing verification commands, and avoid duplicating files.
4. If the user only wants process advice, answer from `references/install-and-use.md`, `references/official-patterns.md`, and `references/prompt-recipes.md` without creating files.
5. If the team has one recurring workflow that keeps repeating in prompts, seed or refine a narrow repo-local skill instead of bloating `AGENTS.md`.

## Bootstrap flow

1. Encode durable repo instructions in `AGENTS.md`.
   - Keep repo layout, commands, constraints, and verification criteria there.
   - Keep the file short and accurate.
   - If the repo needs local exceptions, place `AGENTS.override.md` closer to the subdirectory that needs them.
2. Encode long-running execution structure in `PLANS.md`.
   - Use it for multi-step work, migrations, and ambiguous tasks.
   - Keep each plan explicit about scope, risks, checkpoints, and validation.
3. Encode review behavior in `code_review.md`.
   - Make correctness, regressions, tests, and security checks explicit.
4. Create `.codex/config.toml.sample`.
   - Keep safe defaults.
   - Use it as a reviewed starting point before copying to `.codex/config.toml`.
5. If the repository has repeated task classes, create a repo-scoped skill under `.agents/skills/<name>/SKILL.md`.
   - Keep each skill focused on one job.
   - Put durable workflow details in the skill instead of repeating them in prompts.
6. Run `scripts/validate_codex_workflow.py --repo-root <repo>` and fix all critical findings.

## Editing rules

- Prefer updating existing working commands over inventing new ones.
- Infer commands from the repo first; only leave `TODO` placeholders where the repo truly does not reveal the answer.
- Keep `AGENTS.md` practical. Move longer rubrics and templates into `PLANS.md`, `code_review.md`, or other referenced markdown files.
- Put durable rules in `AGENTS.md` or repo skills. Put task-specific details in the prompt or current plan.
- Keep approval and sandbox settings conservative by default. Only loosen them intentionally for trusted repos.
- Never overwrite existing guidance blindly. Merge with it.
- Always define what "done" means in terms of checks, behavior, and deliverables.

## Prompting pattern to use after bootstrap

Use the four-part prompt pattern from `references/prompt-recipes.md`:

- Goal
- Context
- Constraints
- Done when

For difficult tasks, start with a plan before asking Codex to edit files. Prefer smaller, well-scoped tasks over broad rewrites.

## Deliverable shape

When using this skill to scaffold or improve a repo workflow:

1. Summarize what you found in the repo.
2. List the files you created or updated.
3. State the commands or checks the workflow now expects.
4. Call out any remaining `TODO` placeholders or assumptions.
5. Give one or two example prompts the team can start using immediately.

## Resources

- `references/install-and-use.md`: install locations, invocation patterns, and rollout steps
- `references/official-patterns.md`: distilled findings from official Codex docs
- `references/prompt-recipes.md`: reusable prompt templates for planning, implementation, and review
- `references/workflow-checklist.md`: quick audit checklist for a strong Codex setup
- `references/source-map.md`: raw links to the official docs used as references
- `assets/templates/`: file templates copied by the bootstrap script
- `scripts/bootstrap_codex_workflow.py`: scaffolds workflow files into a repo
- `scripts/validate_codex_workflow.py`: checks for missing files, missing sections, and unresolved placeholders
