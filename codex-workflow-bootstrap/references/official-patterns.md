# Official Codex patterns distilled into one workflow

## What Codex natively supports

- Codex reads `AGENTS.md` before doing work.
- Codex discovers guidance from global scope and then walks from project root to the current working directory.
- `AGENTS.override.md` can override `AGENTS.md` at a directory level.
- Skills are available in the Codex CLI, IDE extension, and Codex app.
- A skill is a directory with `SKILL.md` and optional scripts, references, assets, and `agents/openai.yaml`.
- Codex loads only the skill metadata first and then loads the full `SKILL.md` when needed.

## What consistently improves workflow quality

1. Keep durable rules out of ad hoc prompts.
   - Put them into `AGENTS.md`, repo skills, or config.
2. Start difficult tasks with a plan.
   - Keep the implementation prompt downstream of the plan.
3. Structure prompts with:
   - Goal
   - Context
   - Constraints
   - Done when
4. Keep tasks well scoped.
   - Smaller changes are easier to verify and review.
5. Make testing and review explicit.
   - Tell Codex which commands matter and what a passing result looks like.
6. Keep `AGENTS.md` short and practical.
   - Link out to `PLANS.md`, `code_review.md`, or other docs when detail grows.
7. Use MCP only when the needed context lives outside the repo or changes frequently.
8. Convert stable repeated workflows into focused skills.

## Effective layout for a team repo

- `AGENTS.md`
  - repo map
  - install, dev, build, lint, test, and typecheck commands
  - constraints and do-not rules
  - definition of done
- `PLANS.md`
  - template for multi-step work
  - risk and rollback notes
- `code_review.md`
  - correctness, regression, security, performance, and test rubric
- `.codex/config.toml.sample`
  - safe baseline defaults
- `.agents/skills/<narrow-workflow>/SKILL.md`
  - repeated specialized workflows

## Anti-patterns

- giant prompts that repeat the same rules every time
- one oversized `AGENTS.md` full of vague advice
- broad tasks with no plan or no verification criteria
- turning on risky permissions by default
- recurring workflows that stay manual instead of being encoded once
