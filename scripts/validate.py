# 디자인 시스템 문서·주소·링크·공식 자산 무결성을 검증하는 도구
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

from scripts.generate_asset_manifest import MANIFEST, ROOT, build_manifest

REQUIRED_FILES = (
    "README.md",
    "SKILL.md",
    "VS_DESIGN_SYSTEM.md",
    "DESIGN.md",
    "GOVERNANCE.md",
    "ASSET_POLICY.md",
    "CHANGELOG.md",
    "assets/manifest.json",
)

PRIVATE_SOURCE = "https://github.com/mse-lang/venturesquare-design-system"
PUBLIC_DISTRIBUTION = "https://github.com/VScommonBot/venturesquare-design-system"
APPROVED_ADDRESSES = (
    "(06150) 서울특별시 강남구 테헤란로 327, 915호",
    "(13453) 경기도 성남시 수정구 금토동 327 스타트업스퀘어 B동 11층",
)
FORBIDDEN_ADDRESS_FRAGMENTS = (
    "영동대로 646",
    "위레벤646",
    "대왕판교로 645",
)
APPROVED_LOGO_SOURCES = (
    "assets/venturesquare-logo/[벤처스퀘어]Logo.ai",
    "assets/venturesquare-logo/벤처스퀘어_Logo.svg",
)
FORBIDDEN_UNSUPPORTED_CLAIMS = (
    "대한민국 대표 스타트업 ACCELERATOR",
    "the most utilized growth infrastructure",
)
REFERENCE_LINK = re.compile(
    r"(?m)^\s*\[[^\]]+\]:\s*(?:<([^>]+)>|(\S+))"
)


def markdown_files() -> list[Path]:
    excluded = {".git", ".venv", "node_modules"}
    return [
        path
        for path in ROOT.rglob("*.md")
        if not excluded.intersection(path.relative_to(ROOT).parts)
    ]


def closing_delimiter(
    text: str, start: int, opening: str, closing: str
) -> int | None:
    depth = 1
    index = start + 1
    while index < len(text):
        if text[index] == "\\":
            index += 2
            continue
        if text[index] == opening:
            depth += 1
        elif text[index] == closing:
            depth -= 1
            if depth == 0:
                return index
        index += 1
    return None


def markdown_targets(text: str) -> list[str]:
    targets: list[str] = []
    index = 0
    while index < len(text):
        if text[index] != "[":
            index += 1
            continue
        label_end = closing_delimiter(text, index, "[", "]")
        if label_end is None:
            break
        cursor = label_end + 1
        while cursor < len(text) and text[cursor] in " \t":
            cursor += 1
        if cursor >= len(text) or text[cursor] != "(":
            index = label_end + 1
            continue
        cursor += 1
        while cursor < len(text) and text[cursor] in " \t":
            cursor += 1
        paren_end = closing_delimiter(text, cursor - 1, "(", ")")
        if paren_end is None:
            index = label_end + 1
            continue
        if cursor < paren_end and text[cursor] == "<":
            angle_end = cursor + 1
            while angle_end < paren_end and text[angle_end] != ">":
                angle_end += 2 if text[angle_end] == "\\" else 1
            if angle_end < paren_end:
                targets.append(text[cursor + 1 : angle_end])
                index = paren_end + 1
                continue
        raw_target = text[cursor:paren_end].strip()
        if raw_target:
            targets.append(raw_target.split(maxsplit=1)[0])
        index = paren_end + 1
    for angle_target, plain_target in REFERENCE_LINK.findall(text):
        targets.append(angle_target or plain_target)
    return targets


def validate_required_files(errors: list[str]) -> None:
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).exists():
            errors.append(f"required file missing: {relative}")


def validate_repository_roles(errors: list[str]) -> None:
    for relative in ("README.md", "SKILL.md", "GOVERNANCE.md"):
        text = (ROOT / relative).read_text(encoding="utf-8")
        if PRIVATE_SOURCE not in text:
            errors.append(f"{relative}: private management source URL missing")
        if PUBLIC_DISTRIBUTION not in text:
            errors.append(f"{relative}: public distribution URL missing")


def validate_addresses(errors: list[str]) -> None:
    guide = (ROOT / "VS_DESIGN_SYSTEM.md").read_text(encoding="utf-8")
    for approved in APPROVED_ADDRESSES:
        if approved not in guide:
            errors.append(f"VS_DESIGN_SYSTEM.md: approved address missing: {approved}")
    for path in markdown_files():
        text = path.read_text(encoding="utf-8")
        for forbidden in FORBIDDEN_ADDRESS_FRAGMENTS:
            if forbidden in text:
                errors.append(
                    f"{path.relative_to(ROOT)}: retired address found: {forbidden}"
                )


def validate_logo_sources(errors: list[str]) -> None:
    guide = (ROOT / "VS_DESIGN_SYSTEM.md").read_text(encoding="utf-8")
    for relative in APPROVED_LOGO_SOURCES:
        if not (ROOT / relative).is_file():
            errors.append(f"approved logo source missing: {relative}")
        if relative not in guide:
            errors.append(f"VS_DESIGN_SYSTEM.md: logo source reference missing: {relative}")


def validate_public_claims(errors: list[str]) -> None:
    for path in markdown_files():
        text = path.read_text(encoding="utf-8").lower()
        for forbidden in FORBIDDEN_UNSUPPORTED_CLAIMS:
            if forbidden.lower() in text:
                errors.append(
                    f"{path.relative_to(ROOT)}: unsupported superlative claim: {forbidden}"
                )


def validate_asset_formats(errors: list[str]) -> None:
    for path in (ROOT / "assets").rglob("*"):
        if path.is_file() and path.suffix.lower() in {".jpg", ".jpeg"}:
            errors.append(f"unapproved JPG asset: {path.relative_to(ROOT)}")


def validate_asset_manifest(errors: list[str]) -> None:
    try:
        tracked = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"asset manifest unreadable: {exc}")
        return
    current = build_manifest()
    if tracked != current:
        errors.append("assets/manifest.json is stale; run scripts/generate_asset_manifest.py")
    manifest_files = current.get("files")
    if not isinstance(manifest_files, list):
        errors.append("asset manifest files field is not a list")
        return
    for entry in manifest_files:
        if not isinstance(entry, dict):
            errors.append("asset manifest contains a non-object entry")
        elif entry.get("classification") == "unclassified":
            errors.append(f"asset classification missing: {entry.get('path', '<unknown>')}")


def local_link_issue(path: Path, raw_target: str) -> str | None:
    root = ROOT.resolve()
    target = raw_target.strip().strip("<>")
    if target.lower().startswith(("http://", "https://", "mailto:")):
        return None
    if target.startswith("#"):
        return None
    relative = unquote(target.split("#", 1)[0].split("?", 1)[0])
    if not relative:
        return None
    candidate = (path.parent / relative).resolve()
    try:
        candidate.relative_to(root)
    except ValueError:
        return f"{path.relative_to(ROOT)}: local link escapes repository: {target}"
    if not candidate.exists():
        return f"{path.relative_to(ROOT)}: broken local link: {target}"
    return None


def validate_markdown_links(errors: list[str]) -> None:
    for path in markdown_files():
        text = path.read_text(encoding="utf-8")
        for raw_target in markdown_targets(text):
            issue = local_link_issue(path, raw_target)
            if issue:
                errors.append(issue)


def main() -> int:
    errors: list[str] = []
    validate_required_files(errors)
    if not errors:
        validate_repository_roles(errors)
        validate_addresses(errors)
        validate_logo_sources(errors)
        validate_public_claims(errors)
        validate_asset_formats(errors)
        validate_asset_manifest(errors)
        validate_markdown_links(errors)

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print("VALIDATION PASSED")
    print("- required documents present")
    print("- repository roles consistent")
    print("- approved addresses present; retired addresses absent")
    print("- approved logo sources present and referenced")
    print("- unsupported superlative claims absent")
    print("- local Markdown links valid")
    print("- asset formats and SHA-256 manifest valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
