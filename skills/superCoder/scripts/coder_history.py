"""Locate prior decisions and failed checks without treating matches as approvals."""
import argparse
import json
from pathlib import Path

FOLDERS = ("decisions", "plans", "validation", "analysis")
FILES = ("requirement-delivery-summary.md", "light-task.md", "gates.md")
MAX_BYTES = 256 * 1024


def lookup(root, terms, projects=(), limit=12):
    root = root.resolve(strict=True)
    if not root.is_dir() or not 1 <= limit <= 50:
        raise ValueError("expected a directory and a limit between 1 and 50")
    terms = list(dict.fromkeys(t.strip().casefold() for t in terms))
    if not terms or len(terms) > 8 or not all(terms):
        raise ValueError("supply 1-8 nonempty literal terms")
    if projects:
        if any(not name or Path(name).name != name or name in (".", "..") for name in projects):
            raise ValueError("project must be a directory name")
        dirs = [root / name for name in dict.fromkeys(projects)]
        if any(d.is_symlink() or not d.is_dir() for d in dirs):
            raise ValueError("invalid or missing project")
    else:
        dirs = sorted((d for d in root.iterdir() if not d.name.startswith((".", "_"))
                       and not d.is_symlink() and d.is_dir()), reverse=True)
    hits = {}
    partial = len(dirs) > 80
    for directory in dirs[:80]:
        paths = [directory / name for name in FILES]
        for folder in FOLDERS:
            sub = directory / folder
            if sub.is_symlink():
                partial = True
                continue
            if sub.is_dir():
                entries = sorted(sub.glob("*.md"), reverse=True)
                partial |= len(entries) > 12
                paths.extend(entries[:12])
        for path in paths:
            if path.is_symlink():
                partial = True
                continue
            if not path.is_file():
                continue
            try:
                with path.open("rb") as stream:
                    data = stream.read(MAX_BYTES + 1)
            except OSError:
                partial = True
                continue
            partial |= len(data) > MAX_BYTES
            lines = data[:MAX_BYTES].decode("utf-8", errors="replace").casefold().splitlines()
            matches = {}
            for number, line in enumerate(lines, 1):
                for term in terms:
                    if term in line:
                        matches.setdefault(term, number)
            if matches:
                hits.setdefault(directory.name, []).append({
                    "path": path.relative_to(root).as_posix(), "lines": matches,
                })
    # Interleave projects so a long review history cannot crowd out older decisions.
    for rows in hits.values():
        rows.sort(key=lambda r: -len(r["lines"]))
    ranked = sorted(hits.values(), key=lambda rows: -len(rows[0]["lines"]))
    results = [row[i] for i in range(max(map(len, ranked), default=0)) for row in ranked if i < len(row)]
    return {"candidates": results[:limit], "partial": partial or len(results) > limit}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--artifact-root", required=True, type=Path)
    parser.add_argument("--term", action="append", required=True)
    parser.add_argument("--project", action="append", default=[])
    parser.add_argument("--limit", type=int, default=12)
    args = parser.parse_args()
    try:
        print(json.dumps(lookup(args.artifact_root, args.term, args.project, args.limit), ensure_ascii=False))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
