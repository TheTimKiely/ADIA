"""Install only missing starter files into an existing local project."""
import argparse
from pathlib import Path
import shutil
import sys

SOURCE = Path(__file__).resolve().parent / "project"


def install(target: Path, dry_run: bool = False) -> int:
    if not target.is_dir():
        print(f"Target must be an existing directory: {target}", file=sys.stderr)
        return 2
    target = target.resolve()
    conflicts: list[str] = []
    added = 0
    for source in sorted(SOURCE.rglob("*")):
        if not source.is_file() or "__pycache__" in source.parts:
            continue
        rel = source.relative_to(SOURCE)
        destination = target / rel
        # Never write through an existing symlink or a non-directory ancestor.
        if any(p.is_symlink() or (p.exists() and not p.is_dir())
               for p in destination.parents if p.is_relative_to(target)):
            conflicts.append(f"{rel} (ancestor conflict)")
            continue
        if destination.is_symlink():
            conflicts.append(f"{rel} (symlink)")
        elif destination.exists():
            if not destination.is_file() or destination.read_bytes() != source.read_bytes():
                conflicts.append(str(rel))
            else:
                print(f"Already matches: {rel}")
        else:
            print(f"{'Would add' if dry_run else 'Adding'}: {rel}")
            if not dry_run:
                destination.parent.mkdir(parents=True, exist_ok=True)
                with destination.open("xb") as out, source.open("rb") as inp:
                    shutil.copyfileobj(inp, out)
            added += 1
    print(f"{'Planned' if dry_run else 'Added'} {added} file(s). Existing files were preserved.")
    if conflicts:
        print("Review and merge these existing paths manually:")
        print("\n".join(f"  {p}" for p in conflicts))
        return 2
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root", type=Path, help="Existing repository directory")
    parser.add_argument("--dry-run", action="store_true", help="Preview without writing")
    args = parser.parse_args()
    raise SystemExit(install(args.project_root, args.dry_run))
