#!/usr/bin/env python3
"""Validate the presence and quality of a Codex workflow scaffold."""

from __future__ import annotations

import argparse
from pathlib import Path

REQUIRED_FILES = [
    "AGENTS.md",
    "PLANS.md",
    "code_review.md",
]

RECOMMENDED_FILES = [
    ".codex/config.toml",
    ".codex/config.toml.sample",
]

REQUIRED_AGENTS_SECTIONS = [
    "## Repo Map",
    "## Commands",
    "## Constraints",
    "## Done When",
]

REQUIRED_PLAN_SECTIONS = [
    "## Task",
    "## Context",
    "## Constraints",
    "## Plan",
    "## Validation",
]

REQUIRED_REVIEW_SECTIONS = [
    "## Correctness",
    "## Regression risk",
    "## Testing",
]

PLACEHOLDER_MARKERS = [
    "TODO:",
    "__PROJECT_NAME__",
    "__REPO_MAP_LINES__",
    "__REPO_SKILL_NAME__",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate a Codex workflow scaffold.")
    parser.add_argument("--repo-root", default=".", help="Repository root to inspect.")
    return parser.parse_args()


def find_missing_sections(text: str, sections: list[str]) -> list[str]:
    return [section for section in sections if section not in text]


def has_placeholder(text: str) -> list[str]:
    return [marker for marker in PLACEHOLDER_MARKERS if marker in text]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def main() -> int:
    args = parse_args()
    repo_root = Path(args.repo_root).resolve()

    errors: list[str] = []
    warnings: list[str] = []
    infos: list[str] = []

    for relative in REQUIRED_FILES:
        path = repo_root / relative
        if not path.exists():
            errors.append(f"Missing required file: {relative}")
        else:
            infos.append(f"Found required file: {relative}")

    if not any((repo_root / candidate).exists() for candidate in RECOMMENDED_FILES):
        warnings.append("Missing .codex/config.toml or .codex/config.toml.sample")
    else:
        infos.append("Found Codex config file or sample")

    agents_text = read_text(repo_root / "AGENTS.md")
    if agents_text:
        missing = find_missing_sections(agents_text, REQUIRED_AGENTS_SECTIONS)
        for section in missing:
            errors.append(f"AGENTS.md is missing section: {section}")
        for marker in has_placeholder(agents_text):
            warnings.append(f"AGENTS.md still contains placeholder marker: {marker}")

    plans_text = read_text(repo_root / "PLANS.md")
    if plans_text:
        missing = find_missing_sections(plans_text, REQUIRED_PLAN_SECTIONS)
        for section in missing:
            errors.append(f"PLANS.md is missing section: {section}")
        for marker in has_placeholder(plans_text):
            warnings.append(f"PLANS.md still contains placeholder marker: {marker}")

    review_text = read_text(repo_root / "code_review.md")
    if review_text:
        missing = find_missing_sections(review_text, REQUIRED_REVIEW_SECTIONS)
        for section in missing:
            errors.append(f"code_review.md is missing section: {section}")
        for marker in has_placeholder(review_text):
            warnings.append(f"code_review.md still contains placeholder marker: {marker}")

    config_path = repo_root / ".codex" / "config.toml"
    config_sample_path = repo_root / ".codex" / "config.toml.sample"
    config_text = read_text(config_path) or read_text(config_sample_path)
    if config_text:
        if "approval_policy" not in config_text:
            warnings.append("Codex config does not mention approval_policy")
        if "sandbox_mode" not in config_text:
            warnings.append("Codex config does not mention sandbox_mode")
        if "project_doc_fallback_filenames" not in config_text:
            warnings.append("Codex config does not mention project_doc_fallback_filenames")

    repo_skills_root = repo_root / ".agents" / "skills"
    if repo_skills_root.exists():
        skill_files = list(repo_skills_root.glob("*/SKILL.md"))
        infos.append(f"Found {len(skill_files)} repo-local skill(s) under .agents/skills")
    else:
        warnings.append("No repo-local skills found under .agents/skills")

    print(f"Repository root: {repo_root}")
    print("\nInfo:")
    for item in infos:
        print(f"- {item}")

    print("\nWarnings:")
    if warnings:
        for item in warnings:
            print(f"- {item}")
    else:
        print("- none")

    print("\nErrors:")
    if errors:
        for item in errors:
            print(f"- {item}")
    else:
        print("- none")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
