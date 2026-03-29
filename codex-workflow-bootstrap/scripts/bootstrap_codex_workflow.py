#!/usr/bin/env python3
"""Scaffold a Codex workflow into a repository."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
from typing import Dict

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
TEMPLATES_DIR = SKILL_DIR / "assets" / "templates"


def render_template(path: Path, replacements: Dict[str, str]) -> str:
    text = path.read_text(encoding="utf-8")
    for key, value in replacements.items():
        text = text.replace(key, value)
    return text


def bullet_lines(values: list[str], default_text: str) -> str:
    clean = [v.strip() for v in values if v and v.strip()]
    if not clean:
        clean = [default_text]
    return "\n".join(f"- {item}" for item in clean)


def write_file(path: Path, content: str, force: bool) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not force:
        return f"SKIPPED {path}"
    path.write_text(content, encoding="utf-8")
    return f"WROTE   {path}"


def default_command(label: str) -> str:
    return f"TODO: set {label} command"


def title_case(name: str) -> str:
    return " ".join(part.capitalize() for part in name.replace("_", "-").split("-"))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Scaffold a Codex workflow into a repository.")
    parser.add_argument("--repo-root", default=".", help="Repository root to scaffold into.")
    parser.add_argument("--project-name", default=None, help="Human-readable project name.")
    parser.add_argument("--install", default=default_command("install"))
    parser.add_argument("--dev", default=default_command("dev"))
    parser.add_argument("--lint", default=default_command("lint"))
    parser.add_argument("--test", default=default_command("test"))
    parser.add_argument("--typecheck", default=default_command("typecheck"))
    parser.add_argument("--build", default=default_command("build"))
    parser.add_argument("--repo-map", action="append", default=[], help="Repeatable repo map bullet.")
    parser.add_argument("--constraint", action="append", default=[], help="Repeatable constraint bullet.")
    parser.add_argument("--done-criterion", action="append", default=[], help="Repeatable done-when bullet.")
    parser.add_argument("--override-path", default=None, help="Optional subdirectory for AGENTS.override.md.")
    parser.add_argument("--override-focus", default="TODO: describe the local workflow focus")
    parser.add_argument("--override-test", default=default_command("targeted test"))
    parser.add_argument("--seed-repo-skill", default=None, help="Optional repo skill name to scaffold under .agents/skills/.")
    parser.add_argument("--seed-repo-skill-description", default="focused repo-local workflow. refine this description before relying on implicit invocation.")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo_root = Path(args.repo_root).resolve()
    project_name = args.project_name or repo_root.name

    repo_map_lines = bullet_lines(
        args.repo_map,
        "TODO: describe the key directories, packages, and entry points in this repo",
    )
    constraint_lines = bullet_lines(
        args.constraint,
        "TODO: add the rules, forbidden changes, and compatibility constraints that matter here",
    )
    done_lines = bullet_lines(
        args.done_criterion,
        "TODO: define what must be true before the task is complete",
    )

    replacements = {
        "__PROJECT_NAME__": project_name,
        "__REPO_MAP_LINES__": repo_map_lines,
        "__INSTALL_COMMAND__": args.install,
        "__DEV_COMMAND__": args.dev,
        "__LINT_COMMAND__": args.lint,
        "__TEST_COMMAND__": args.test,
        "__TYPECHECK_COMMAND__": args.typecheck,
        "__BUILD_COMMAND__": args.build,
        "__CONSTRAINT_LINES__": constraint_lines,
        "__DONE_WHEN_LINES__": done_lines,
        "__OVERRIDE_PATH__": args.override_path or "TODO: set override path",
        "__OVERRIDE_FOCUS__": args.override_focus,
        "__OVERRIDE_TEST_COMMAND__": args.override_test,
    }

    actions: list[str] = []
    actions.append(
        write_file(
            repo_root / "AGENTS.md",
            render_template(TEMPLATES_DIR / "AGENTS.md.template", replacements),
            args.force,
        )
    )
    actions.append(
        write_file(
            repo_root / "PLANS.md",
            render_template(TEMPLATES_DIR / "PLANS.md.template", replacements),
            args.force,
        )
    )
    actions.append(
        write_file(
            repo_root / "code_review.md",
            render_template(TEMPLATES_DIR / "code_review.md.template", replacements),
            args.force,
        )
    )
    actions.append(
        write_file(
            repo_root / ".codex" / "config.toml.sample",
            render_template(TEMPLATES_DIR / "config.toml.template", replacements),
            args.force,
        )
    )

    if args.override_path:
        actions.append(
            write_file(
                repo_root / args.override_path / "AGENTS.override.md",
                render_template(TEMPLATES_DIR / "AGENTS.override.md.template", replacements),
                args.force,
            )
        )

    if args.seed_repo_skill:
        skill_name = args.seed_repo_skill.strip().lower()
        skill_title = title_case(skill_name)
        skill_replacements = dict(replacements)
        skill_replacements.update(
            {
                "__REPO_SKILL_NAME__": skill_name,
                "__REPO_SKILL_TITLE__": skill_title,
                "__REPO_SKILL_DESCRIPTION__": args.seed_repo_skill_description,
            }
        )
        skill_root = repo_root / ".agents" / "skills" / skill_name
        actions.append(
            write_file(
                skill_root / "SKILL.md",
                render_template(TEMPLATES_DIR / "repo-skill-template" / "SKILL.md", skill_replacements),
                args.force,
            )
        )
        actions.append(
            write_file(
                skill_root / "agents" / "openai.yaml",
                render_template(
                    TEMPLATES_DIR / "repo-skill-template" / "agents" / "openai.yaml",
                    skill_replacements,
                ),
                args.force,
            )
        )

    print(f"Repository root: {repo_root}")
    for action in actions:
        print(action)

    print("\nNext steps:")
    print("1. Fill every TODO in AGENTS.md, PLANS.md, and code_review.md.")
    print("2. Review .codex/config.toml.sample before copying it to .codex/config.toml.")
    print("3. Run scripts/validate_codex_workflow.py --repo-root <repo>.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
