# Repo Agent Guide

## Scope
- Repository root is for coordination and shared docs.
- The only application currently lives in `web/`.
- Keep `web/AGENTS.md` in scope for app-level Next.js rules. This root file does not replace it.

## Working Directory
- Run Node and Next.js commands from `web/`.
- Treat npm as the canonical package manager because `web/package-lock.json` is present.

## Baseline Commands
- Install: `cd web && npm ci`
- Dev: `cd web && npm run dev`
- Lint: `cd web && npm run lint`
- Typecheck: `cd web && npx tsc --noEmit`
- Test: no test script is configured yet. Use lint + typecheck + build as the current verification gate.
- Build: `cd web && npm run build`

## Repo Notes
- App Router code lives under `web/app/`.
- Styling is Tailwind CSS v4 via `web/app/globals.css`.
- `web/package.json` already includes Supabase, Framer Motion, Mammoth, PDF.js, Lucide, and Zustand. Avoid adding overlapping libraries without a clear reason.
- Do not commit generated output such as `web/.next/` or `web/node_modules/`.
- When scripts or workflow expectations change, update this file, `PLANS.md`, `code_review.md`, and `.codex/config.toml.sample` together.
