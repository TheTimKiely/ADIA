"""Run the repository owner's configured verification commands in order."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "docs" / "engineering" / "verification.json"


def load_commands(path: Path) -> list[dict]:
    config = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(config, dict) or not isinstance(config.get("commands"), list):
        raise ValueError("Expected an object with a commands list")
    commands = config["commands"]
    if not commands:
        raise ValueError("No verification commands configured; edit verification.json first")
    for item in commands:
        if not isinstance(item, dict):
            raise ValueError("Each command must be an object")
        name, argv = item.get("name"), item.get("argv")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("A command needs a name")
        if not isinstance(argv, list) or not argv or not all(isinstance(x, str) and x and "\x00" not in x for x in argv):
            raise ValueError(f"Invalid argv for {name}")
        timeout = item.get("timeout_seconds", 300)
        if type(timeout) is not int or timeout <= 0:
            raise ValueError(f"Invalid timeout for {name}")
    return commands


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-config", action="store_true",
                        help="Validate configuration without running configured commands")
    args = parser.parse_args()
    try:
        commands = load_commands(CONFIG)
    except (OSError, ValueError) as exc:
        print(f"Verification configuration error: {exc}", file=sys.stderr)
        return 2
    if args.check_config:
        print(f"{len(commands)} verification command(s) configured. No commands executed.")
        return 0
    for item in commands:
        argv = [sys.executable if arg == "{python}" else arg for arg in item["argv"]]
        print(f"Running {item['name']}: {argv!r}", flush=True)
        try:
            result = subprocess.run(argv, cwd=ROOT, shell=False,
                                    timeout=item.get("timeout_seconds", 300), check=False)
        except (OSError, subprocess.TimeoutExpired) as exc:
            print(f"Verification failed: {exc}", file=sys.stderr)
            return 1
        if result.returncode != 0:
            print(f"FAILED: {item['name']} (exit {result.returncode})", file=sys.stderr)
            return 1
        print(f"PASSED: {item['name']}", flush=True)
    print("All configured commands passed. Check requirement coverage separately.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
