# Install and use this skill with Codex

## Recommended install locations

Use one of these locations depending on scope:

- Repository scope: `<repo>/.agents/skills/codex-workflow-bootstrap/`
- User scope: `$HOME/.agents/skills/codex-workflow-bootstrap/`

Repository scope is best when the workflow is specific to one codebase. User scope is best when you want the same workflow helper available everywhere.

## Install from the packaged archive

1. Unzip `skill.zip`.
2. Move the `codex-workflow-bootstrap` folder into either:
   - `<repo>/.agents/skills/`
   - `$HOME/.agents/skills/`
3. Start Codex in that repo, or restart Codex if it was already running.

## How to invoke it

Use explicit invocation when you want deterministic activation:

- In the CLI or IDE, run `/skills` to confirm the skill is visible.
- In the CLI or IDE, type `$codex-workflow-bootstrap` and then your request.

Examples:

- `$codex-workflow-bootstrap bootstrap this pnpm monorepo for codex`
- `$codex-workflow-bootstrap create AGENTS.md, PLANS.md, and a review rubric for this repo`
- `$codex-workflow-bootstrap tighten our codex workflow for services/payments`

Implicit activation can also work if the task clearly matches the skill description, but explicit invocation is the safer default for setup work.

## First rollout sequence

Use this sequence in a new repo:

1. Ask Codex to inspect the repo and identify commands, package manager, and key directories.
2. Ask it to run this skill and scaffold the workflow files.
3. Review the generated `AGENTS.md`, `PLANS.md`, `code_review.md`, and `.codex/config.toml.sample`.
4. Fill any `TODO` placeholders.
5. Run the validation script from this skill.
6. Commit the repo-scoped workflow files.

## Ongoing maintenance pattern

- Update `AGENTS.md` when Codex repeats the same mistake twice.
- Add `AGENTS.override.md` close to a subdirectory when local rules differ.
- Add a repo-local skill under `.agents/skills/` when a repeated workflow gets too detailed for `AGENTS.md`.
- Keep commands and done criteria current whenever the build or test setup changes.
