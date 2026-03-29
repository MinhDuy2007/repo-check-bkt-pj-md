# Code Review Guide

## Review Priorities
1. Correctness and behavior regressions
2. Next.js App Router and server/client boundary issues
3. Security, secret handling, and data exposure
4. Missing verification or missing tests
5. Maintainability and style

## Repo-Specific Checks
- Request or run evidence for:
  - `cd web && npm run lint`
  - `cd web && npx tsc --noEmit`
  - `cd web && npm run build`
- Treat `web/AGENTS.md` as mandatory context for Next.js changes.
- Reject generated changes from `web/.next/` and `web/node_modules/`.
- Check that `"use client"` exists only where needed.
- Ensure browser-only libraries are not imported into server-only code.
- Watch for Supabase key leakage or auth logic drifting into the wrong runtime.
- Keep metadata, layout, and global CSS changes intentional; scaffold-sized apps regress easily from broad global edits.

## Review Output
- Findings first, ordered by severity.
- Include exact file and line references.
- Call out missing verification separately when commands were not run.
- If there are no findings, say so explicitly and mention residual risk or coverage gaps.
