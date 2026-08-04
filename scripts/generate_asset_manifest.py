# 공식 디자인 자산의 해시와 기본 메타데이터를 결정적으로 생성하는 도구
from __future__ import annotations

import hashlib
import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
MANIFEST = ASSETS / "manifest.json"


def png_dimensions(path: Path) -> dict[str, int]:
    with path.open("rb") as stream:
        if stream.read(8) != b"\x89PNG\r\n\x1a\n":
            return {}
        length = struct.unpack(">I", stream.read(4))[0]
        chunk_type = stream.read(4)
        if chunk_type != b"IHDR" or length < 8:
            return {}
        width, height = struct.unpack(">II", stream.read(8))
        return {"width": width, "height": height}


def file_entry(path: Path) -> dict[str, object]:
    data = path.read_bytes()
    relative = path.relative_to(ROOT).as_posix()
    entry: dict[str, object] = {
        "path": relative,
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
    }
    if relative.startswith("assets/template-screenshots/"):
        entry.update(
            {
                "classification": "ai-generated-reference-mockup",
                "ai_generated": True,
                "official_logo_composited_after_generation": True,
            }
        )
    elif "/variants/" in relative:
        entry.update(
            {
                "classification": "approved-logo-export",
                "ai_generated": False,
            }
        )
    elif relative.startswith("assets/venturesquare-logo/"):
        entry.update(
            {
                "classification": "official-logo-source",
                "ai_generated": False,
            }
        )
    else:
        entry.update(
            {
                "classification": "unclassified",
                "ai_generated": False,
            }
        )
    if path.suffix.lower() == ".png":
        entry.update(png_dimensions(path))
    return entry


def build_manifest() -> dict[str, object]:
    files = [
        file_entry(path)
        for path in sorted(ASSETS.rglob("*"))
        if path.is_file() and path != MANIFEST
    ]
    return {
        "schema_version": 1,
        "usage_policy": "ASSET_POLICY.md",
        "files": files,
    }


def main() -> None:
    MANIFEST.write_text(
        json.dumps(build_manifest(), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote {MANIFEST.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
