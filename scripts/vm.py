#!/usr/bin/env python3
"""Manage the single-entry Vibe Motion collection and its branch guides."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog"
ROOT_SKILL = ROOT / "SKILL.md"


def load_json(name: str) -> dict:
    path = CATALOG / name
    if not path.is_file():
        raise SystemExit(f"Missing {path}. Run `python scripts/vm.py catalog` first.")
    return json.loads(path.read_text(encoding="utf-8"))


def parse_frontmatter(text: str) -> tuple[str, str]:
    name = ""
    description = ""
    match = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not match:
        return name, description
    for line in match.group(1).splitlines():
        if line.startswith("name:"):
            name = line.split(":", 1)[1].strip().strip("\"'")
        elif line.startswith("description:"):
            description = line.split(":", 1)[1].strip().strip("\"'")
    return name, re.sub(r"\s+", " ", description).strip()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def guide_entries() -> list[dict]:
    entries = []
    for guide_file in sorted(ROOT.rglob("GUIDE.md")):
        relative = guide_file.relative_to(ROOT)
        if ".git" in relative.parts:
            continue
        text = guide_file.read_text(encoding="utf-8", errors="replace")
        original = re.search(r"Original frontmatter preserved for provenance:\s*\n(---.*?---)", text, re.S)
        name, description = parse_frontmatter(original.group(1)) if original else ("", "")
        entries.append({
            "name": name or guide_file.parent.name,
            "path": relative.parent.as_posix(),
            "entry": relative.as_posix(),
            "group": relative.parts[1] if relative.parts[0] == "branches" and len(relative.parts) > 2 else relative.parts[0],
            "kind": "project-guide" if relative.parts[0] == "projects" else "branch-guide",
            "description": description,
            "sha256": sha256(guide_file),
        })
    return entries


def command_catalog(_args: argparse.Namespace) -> int:
    root_name, root_description = parse_frontmatter(ROOT_SKILL.read_text(encoding="utf-8"))
    root_entry = {
        "name": root_name or ROOT.name,
        "path": ".",
        "entry": "SKILL.md",
        "kind": "registered-router",
        "description": root_description,
        "sha256": sha256(ROOT_SKILL),
    }
    guides = guide_entries()
    payload = {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "registeredCount": 1,
        "guideCount": len(guides),
        "rule": "Only SKILL.md at the collection root is a registered skill. GUIDE.md files are on-demand branch documentation and must never be installed as separate skill directories.",
        "skills": [root_entry],
        "guides": guides,
    }
    path = CATALOG / "skills.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    repos_path = CATALOG / "repos.json"
    if repos_path.is_file():
        repos = json.loads(repos_path.read_text(encoding="utf-8"))
        repos["singleEntry"] = {
            "router": "SKILL.md",
            "registeredSkillCount": 1,
            "guideFilename": "GUIDE.md",
            "guideCount": len(guides),
            "rule": "Nested GUIDE.md files are not agent registrations. vm.py copy restores original SKILL.md only inside writable project copies where the project runtime requires them.",
        }
        repos_path.write_text(json.dumps(repos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Registered skills: 1 ({root_entry['name']})")
    print(f"Branch/project guides: {len(guides)}")
    print(f"Updated {path}")
    return 0


def command_find(args: argparse.Namespace) -> int:
    terms = [part.lower() for query in args.query for part in query.split() if part.strip()]
    catalog = load_json("skills.json")
    entries = catalog.get("skills", []) + catalog.get("guides", [])
    matches = []
    for entry in entries:
        haystack = " ".join(str(entry.get(key, "")) for key in ("name", "path", "description")).lower()
        if all(term in haystack for term in terms):
            matches.append(entry)
    for entry in matches[: args.limit]:
        print(f"{entry['kind']} {entry['name']}\n  {entry['entry']}")

    project_matches = []
    seen_paths = set()
    for record in load_json("repos.json")["records"]:
        relative = record["path"]
        if relative == "." or relative in seen_paths:
            continue
        seen_paths.add(relative)
        project_dir = ROOT / relative
        searchable = " ".join(str(record.get(key, "")) for key in ("id", "repo", "path", "origin"))
        for doc_name in ("README.md", "readme.md", "PROMPT.md"):
            doc = project_dir / doc_name
            if doc.is_file():
                searchable += "\n" + doc.read_text(encoding="utf-8", errors="replace")[:30000]
        if all(term in searchable.lower() for term in terms):
            project_matches.append(record)
    for record in project_matches[: args.limit]:
        print(f"PROJECT {record['id']}\n  {record['path']}\n  source: {record.get('repo') or 'local extension'}")

    total = len(matches) + len(project_matches)
    print(f"\n{len(matches)} guide(s), {len(project_matches)} project(s); limits {args.limit} each.")
    return 0 if total else 1


def command_info(args: argparse.Namespace) -> int:
    records = load_json("repos.json")["records"]
    needle = args.identifier.lower()
    matches = [
        record for record in records
        if needle in record["id"].lower()
        or needle in record["path"].lower()
        or (record.get("repo") and needle in record["repo"].lower())
    ]
    if not matches:
        print(f"No source record for {args.identifier}", file=sys.stderr)
        return 1
    print(json.dumps(matches if len(matches) > 1 else matches[0], ensure_ascii=False, indent=2))
    return 0


def restore_project_skill_docs(destination: Path, source_relative: str) -> list[str]:
    path = CATALOG / "project-skill-sources.json"
    if not path.is_file():
        return []
    documents = json.loads(path.read_text(encoding="utf-8"))["documents"]
    restored = []
    prefix = source_relative.rstrip("/") + "/"
    for document in documents:
        skill_relative = document["skillPath"]
        if not skill_relative.startswith(prefix):
            continue
        target = destination / Path(skill_relative).relative_to(source_relative)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(document["content"], encoding="utf-8", newline="\n")
        restored.append(str(target.relative_to(destination)))
    return restored


def command_copy(args: argparse.Namespace) -> int:
    records = load_json("repos.json")["records"]
    needle = args.project.lower()
    matches = [
        record for record in records
        if record["path"] != "." and (
            record["id"].lower() == needle
            or record["path"].lower() == needle
            or Path(record["path"]).name.lower() == needle
        )
    ]
    if not matches:
        matches = [record for record in records if needle in record["id"].lower() or needle in record["path"].lower()]
    if len(matches) != 1:
        print("Specify a unique project ID or path. Matches:", file=sys.stderr)
        for record in matches:
            print(f"  {record['id']}: {record['path']}", file=sys.stderr)
        return 1
    record = matches[0]
    source = ROOT / record["path"]
    destination = Path(args.destination).expanduser().resolve()
    if destination.exists() and any(destination.iterdir()):
        print(f"Refusing to overwrite non-empty destination: {destination}", file=sys.stderr)
        return 1
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(
        source,
        destination,
        ignore=shutil.ignore_patterns("node_modules", ".git", "__pycache__", ".venv", "venv", "*.pyc"),
        dirs_exist_ok=True,
    )
    restored = restore_project_skill_docs(destination, record["path"])
    print(f"COPIED_FROM={source}")
    print(f"PROJECT_PATH={destination}")
    if restored:
        print(f"RESTORED_PROJECT_SKILL_MD={len(restored)} (only inside this writable project copy)")
    print("Read the project README and package.json before installing dependencies.")
    return 0


def known_legacy_names() -> dict[str, list[dict]]:
    path = CATALOG / "legacy-entries.json"
    if not path.is_file():
        return {}
    entries = json.loads(path.read_text(encoding="utf-8"))["entries"]
    result: dict[str, list[dict]] = {}
    for entry in entries:
        result.setdefault(entry["name"], []).append(entry)
    return result


def command_doctor(args: argparse.Namespace) -> int:
    extra = [
        path for path in ROOT.rglob("SKILL.md")
        if ".git" not in path.parts and path != ROOT_SKILL
    ]
    print(f"COLLECTION_REGISTERED_SKILLS={1 if ROOT_SKILL.is_file() else 0}")
    print(f"COLLECTION_EXTRA_SKILL_MD={len(extra)}")
    for path in extra:
        print(f"  {path.relative_to(ROOT)}")
    roots = [Path(args.skills_root).expanduser().resolve()] if args.skills_root else [ROOT.parent]
    legacy = known_legacy_names()
    for root in roots:
        if not root.is_dir():
            continue
        candidates = []
        for directory in root.iterdir():
            if not directory.is_dir() or directory.name == "vibe-motion":
                continue
            skill_file = directory / "SKILL.md"
            if not skill_file.is_file():
                continue
            name, _ = parse_frontmatter(skill_file.read_text(encoding="utf-8", errors="replace"))
            if name in legacy or directory.name in legacy:
                candidates.append(directory)
        print(f"LEGACY_SIBLINGS_IN {root}: {len(candidates)}")
        for directory in candidates:
            print(f"  {directory.name}")
    return 1 if extra else 0


def command_cleanup_installed(args: argparse.Namespace) -> int:
    skills_root = Path(args.skills_root).expanduser().resolve() if args.skills_root else ROOT.parent
    if not skills_root.is_dir():
        print(f"Skills root does not exist: {skills_root}", file=sys.stderr)
        return 1
    legacy = known_legacy_names()
    if not legacy:
        print("No legacy entry manifest found.", file=sys.stderr)
        return 1
    backup_root = Path(args.backup_root).expanduser().resolve() if args.backup_root else skills_root.parent / "skill-backups"
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    moved = []
    skipped = []
    review = []
    for directory in sorted(skills_root.iterdir(), key=lambda item: item.name.lower()):
        if not directory.is_dir() or directory.name == "vibe-motion":
            continue
        skill_file = directory / "SKILL.md"
        if not skill_file.is_file():
            continue
        name, _ = parse_frontmatter(skill_file.read_text(encoding="utf-8", errors="replace"))
        entries = legacy.get(name) or legacy.get(directory.name)
        if not entries:
            continue
        actual_hash = sha256(skill_file)
        exact = any(entry.get("sha256") == actual_hash for entry in entries)
        if not exact and not args.include_modified:
            review.append(directory)
            print(f"REVIEW_REQUIRED {directory} (SKILL.md differs from the archived edition; use --include-modified to back it up)")
            continue
        if not args.apply:
            label = "WOULD_BACKUP_MODIFIED" if not exact else "WOULD_BACKUP"
            print(f"{label} {directory}")
            continue
        destination = backup_root / f"vibe-motion-legacy-{stamp}" / directory.name
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists():
            skipped.append((directory, f"backup already exists: {destination}"))
            continue
        shutil.move(str(directory), str(destination))
        moved.append((directory, destination))
    if args.apply:
        for source, destination in moved:
            print(f"BACKED_UP {source} -> {destination}")
        for source, reason in skipped:
            print(f"SKIPPED {source}: {reason}", file=sys.stderr)
        print(f"Moved {len(moved)} legacy director{'y' if len(moved) == 1 else 'ies'} to {backup_root}")
        if review:
            print(f"Left {len(review)} same-name modified director{'y' if len(review) == 1 else 'ies'} in place for review.")
    else:
        print("Dry run only. Add --apply to move matching directories outside the skills root.")
    return 1 if skipped else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    find_parser = subparsers.add_parser("find", help="Search branch guides and project documentation")
    find_parser.add_argument("query", nargs="+")
    find_parser.add_argument("--limit", type=int, default=20)
    find_parser.set_defaults(func=command_find)

    info_parser = subparsers.add_parser("info", help="Show exact source and revision information")
    info_parser.add_argument("identifier")
    info_parser.set_defaults(func=command_info)

    copy_parser = subparsers.add_parser("copy", help="Copy a project and restore its runtime skill docs")
    copy_parser.add_argument("project")
    copy_parser.add_argument("destination")
    copy_parser.set_defaults(func=command_copy)

    catalog_parser = subparsers.add_parser("catalog", help="Regenerate the single-entry guide index")
    catalog_parser.set_defaults(func=command_catalog)

    doctor_parser = subparsers.add_parser("doctor", help="Check for extra skill registrations and legacy siblings")
    doctor_parser.add_argument("--skills-root", default="")
    doctor_parser.set_defaults(func=command_doctor)

    cleanup_parser = subparsers.add_parser("cleanup-installed", help="Back up separately installed legacy Vibe skill directories")
    cleanup_parser.add_argument("--skills-root", default="", help="Agent skills root; defaults to the parent of this collection")
    cleanup_parser.add_argument("--backup-root", default="", help="Backup destination outside the skills root")
    cleanup_parser.add_argument("--apply", action="store_true", help="Actually move directories; default is dry-run")
    cleanup_parser.add_argument("--include-modified", action="store_true", help="Also back up same-name directories whose SKILL.md differs from the archived edition")
    cleanup_parser.set_defaults(func=command_cleanup_installed)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
