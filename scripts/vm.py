#!/usr/bin/env python3
"""Search, inspect, copy, and catalog the bundled Vibe Motion collection."""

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


def load_skills() -> dict:
    path = CATALOG / "skills.json"
    if not path.is_file():
        raise SystemExit(f"Missing {path}. Run `python scripts/vm.py catalog` first.")
    return json.loads(path.read_text(encoding="utf-8"))


def load_repos() -> dict:
    path = CATALOG / "repos.json"
    if not path.is_file():
        raise SystemExit(f"Missing {path}.")
    return json.loads(path.read_text(encoding="utf-8"))


def parse_frontmatter(text: str) -> tuple[str, str]:
    name = ""
    description = ""
    if not text.startswith("---"):
        return name, description
    match = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not match:
        return name, description
    lines = match.group(1).splitlines()
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("name:"):
            name = line.split(":", 1)[1].strip().strip("\"'")
        elif line.startswith("description:"):
            raw = line.split(":", 1)[1].strip()
            if raw in {">", ">-", "|", "|-"}:
                values = []
                index += 1
                while index < len(lines) and (not lines[index].strip() or lines[index].startswith((" ", "\t"))):
                    values.append(lines[index].strip())
                    index += 1
                description = " ".join(value for value in values if value)
                continue
            description = raw.strip("\"'")
        index += 1
    return name, re.sub(r"\s+", " ", description).strip()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def command_find(args: argparse.Namespace) -> int:
    terms = [part.lower() for query in args.query for part in query.split() if part.strip()]
    entries = load_skills()["skills"]
    matches = []
    for entry in entries:
        haystack = " ".join(str(entry.get(key, "")) for key in ("name", "path", "description")).lower()
        if all(term in haystack for term in terms):
            matches.append(entry)
    for entry in matches[: args.limit]:
        print(f"SKILL {entry['name']}\n  {entry['entry']}\n  {entry['description'][:360]}")

    project_matches = []
    seen_paths = set()
    for record in load_repos()["records"]:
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
    print(f"\n{len(matches)} skill(s), {len(project_matches)} project(s); limits {args.limit} each.")
    return 0 if total else 1


def command_info(args: argparse.Namespace) -> int:
    records = load_repos()["records"]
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


def command_copy(args: argparse.Namespace) -> int:
    records = load_repos()["records"]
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
    source = ROOT / matches[0]["path"]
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
    print(f"COPIED_FROM={source}")
    print(f"PROJECT_PATH={destination}")
    print("Read the project README and package.json before installing dependencies.")
    return 0


def command_catalog(_args: argparse.Namespace) -> int:
    entries = []
    for skill_file in sorted(ROOT.rglob("SKILL.md")):
        relative = skill_file.relative_to(ROOT)
        if ".git" in relative.parts:
            continue
        name, description = parse_frontmatter(skill_file.read_text(encoding="utf-8", errors="replace"))
        entries.append({
            "name": name or skill_file.parent.name,
            "path": relative.parent.as_posix(),
            "entry": relative.as_posix(),
            "description": description,
            "sha256": sha256(skill_file),
        })
    path = CATALOG / "skills.json"
    existing = {}
    if path.is_file():
        existing = json.loads(path.read_text(encoding="utf-8"))
    payload = {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "count": len(entries),
        "skills": entries,
    }
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Cataloged {len(entries)} SKILL.md files in {path}")
    if existing.get("count") not in (None, len(entries)):
        print(f"Count changed from {existing['count']} to {len(entries)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    find_parser = subparsers.add_parser("find", help="Search skill names, paths, and descriptions")
    find_parser.add_argument("query", nargs="+")
    find_parser.add_argument("--limit", type=int, default=20)
    find_parser.set_defaults(func=command_find)

    info_parser = subparsers.add_parser("info", help="Show exact source and revision information")
    info_parser.add_argument("identifier")
    info_parser.set_defaults(func=command_info)

    copy_parser = subparsers.add_parser("copy", help="Copy a project into a writable workspace")
    copy_parser.add_argument("project")
    copy_parser.add_argument("destination")
    copy_parser.set_defaults(func=command_copy)

    catalog_parser = subparsers.add_parser("catalog", help="Regenerate catalog/skills.json")
    catalog_parser.set_defaults(func=command_catalog)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
