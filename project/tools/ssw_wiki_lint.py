"""Check wiki topic metadata, local Markdown links and index coverage."""
from datetime import date
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
WIKI = ROOT / "docs" / "wiki"
# Supports simple inline Markdown links, including angle-bracketed paths.
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(\s*(?:<([^>\n]+)>|([^\s)]+))(?:\s+\"[^\"]*\")?\s*\)")
FIELDS = re.compile(r"^-\s+(Status|Scope|Reviewed):\s*(.*?)\s*$", re.M)


def visible_text(path: Path) -> str:
    return re.sub(r"^(```|~~~).*?^\1[^\n]*$", "", path.read_text(encoding="utf-8"), flags=re.M | re.S)


def local_targets(path: Path, text: str, issues: list[str]) -> set[Path]:
    result = set()
    for match in LINK.finditer(text):
        raw = match.group(1) or match.group(2)
        url = urlsplit(raw)
        if url.scheme or url.netloc or not url.path:
            continue  # External URLs and fragment anchors are not verified.
        target = (path.parent / unquote(url.path)).resolve()
        if not target.is_relative_to(ROOT):
            issues.append(f"{path.relative_to(ROOT)}: link escapes repository: {raw}")
        elif not target.exists():
            issues.append(f"{path.relative_to(ROOT)}: missing link target: {raw}")
        else:
            result.add(target)
    return result


def main() -> int:
    issues: list[str] = []
    index = WIKI / "index.md"
    if not index.is_file():
        print("Missing docs/wiki/index.md", file=sys.stderr)
        return 1
    indexed = local_targets(index, visible_text(index), issues)
    topics = set((WIKI / "topics").rglob("*.md"))
    for path in sorted(WIKI.rglob("*.md")):
        if path == index:
            continue
        body = visible_text(path)
        targets = local_targets(path, body, issues)
        if path not in topics:
            continue
        label = str(path.relative_to(ROOT))
        if path.resolve() not in indexed:
            issues.append(f"{label}: missing direct index link")
        fields = dict(FIELDS.findall(body))
        status = fields.get("Status")
        if status not in {"draft", "verified", "superseded"}:
            issues.append(f"{label}: invalid or missing Status")
        if not fields.get("Scope"):
            issues.append(f"{label}: missing Scope")
        reviewed = fields.get("Reviewed", "")
        if reviewed != "pending" or status != "draft":
            try:
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", reviewed):
                    raise ValueError
                date.fromisoformat(reviewed)
            except ValueError:
                issues.append(f"{label}: Reviewed must be YYYY-MM-DD (drafts may use pending)")
        source = re.search(r"^## Sources[ \t]*\n(.*?)(?=^## |\Z)", body, re.M | re.S)
        if not source or not source.group(1).strip():
            issues.append(f"{label}: missing sources section")
        elif status == "verified" and not LINK.search(source.group(1)):
            issues.append(f"{label}: verified topic needs an inline source link")
    if issues:
        print("\n".join(issues), file=sys.stderr)
        return 1
    print(f"Wiki structural checks passed ({len(topics)} topics). "
          "Claim accuracy, external URLs, anchors and complex Markdown are not verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
