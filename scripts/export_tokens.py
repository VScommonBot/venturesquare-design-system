# DESIGN.md에서 결정적 JSON·CSS 토큰 내보내기를 생성하고 최신 여부를 검사하는 도구
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = "@google/design.md@0.4.0"
EXPORTS = {
    "dtcg": ROOT / "tokens.json",
    "css-vars": ROOT / "design-tokens.css",
}


def render(format_name: str) -> str:
    result = subprocess.run(
        ["npx", "-y", PACKAGE, "export", "--format", format_name, "DESIGN.md"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail when committed exports differ from DESIGN.md",
    )
    args = parser.parse_args()

    stale: list[str] = []
    for format_name, path in EXPORTS.items():
        generated = render(format_name)
        if args.check:
            try:
                tracked = path.read_text(encoding="utf-8")
            except OSError:
                tracked = ""
            if tracked != generated:
                stale.append(path.name)
        else:
            path.write_text(generated, encoding="utf-8")
            print(f"wrote {path.relative_to(ROOT)}")

    if stale:
        print("TOKEN EXPORT CHECK FAILED")
        for name in stale:
            print(f"- stale or missing: {name}")
        print("run: python3 scripts/export_tokens.py")
        return 1
    if args.check:
        print("TOKEN EXPORT CHECK PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
