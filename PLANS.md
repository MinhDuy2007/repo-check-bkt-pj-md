# Planning Guide

Use a written plan before changes that:
- touch routing, layout, or data flow across multiple screens
- add Supabase integration, auth, or environment-dependent behavior
- introduce client-side state, animations, or browser-only parsing libraries
- span more than 3 files
- change scripts, build behavior, or deployment assumptions

Skip formal plans for isolated copy edits, one-file styling tweaks, or clearly local refactors with no behavior change.

## Baseline
- Fresh setup starts with `cd web && npm ci`.
- Implementation work happens in `web/`; repository root mostly holds coordination files.
- Read `web/AGENTS.md` before changing Next.js code.
- Prefer small vertical slices over broad rewrites.

## Plan Template
### Goal
- State the user-visible outcome.
- State the non-goals.

### Files
- List the exact files expected to change.
- Call out server components, client components, config files, and assets separately when relevant.

### Risks
- Server/client boundary mistakes
- Secret or environment-variable leakage
- Large browser bundles from `pdfjs-dist`, `mammoth`, or animation libraries
- Regressions in metadata, layout, or global CSS

### Verification
- `cd web && npm run lint`
- `cd web && npx tsc --noEmit`
- `cd web && npm run build`
- Tests: none are configured yet. If a change needs automated tests, add a `test` script first and then update `AGENTS.md`, `PLANS.md`, `code_review.md`, and `.codex/config.toml.sample`.
