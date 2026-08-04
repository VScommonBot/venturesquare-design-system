# Markdown 링크 파서와 저장소 경계 검사의 회귀 테스트
from __future__ import annotations

import unittest

from scripts.validate import ROOT, local_link_issue, markdown_targets


class MarkdownTargetTests(unittest.TestCase):
    def test_nested_label(self) -> None:
        self.assertEqual(
            markdown_targets("[nested [label]](./nested.md)"),
            ["./nested.md"],
        )

    def test_nested_parentheses_in_target(self) -> None:
        self.assertEqual(
            markdown_targets("[spec](./docs/file_(draft).md)"),
            ["./docs/file_(draft).md"],
        )

    def test_angle_target_with_spaces(self) -> None:
        self.assertEqual(
            markdown_targets("![alt [x]](<./images/file name.png>)"),
            ["./images/file name.png"],
        )

    def test_reference_target(self) -> None:
        self.assertEqual(
            markdown_targets("[guide][ref]\n\n[ref]: ./GUIDE.md"),
            ["./GUIDE.md"],
        )


class MarkdownBoundaryTests(unittest.TestCase):
    def test_nested_broken_link_and_repository_escape_are_rejected(self) -> None:
        source = ROOT / ".validation-test" / "note.md"
        targets = markdown_targets(
            "[nested [label]](./missing.md)\n[escape](../../outside.md)\n"
        )
        issues = [local_link_issue(source, target) for target in targets]
        self.assertTrue(any(issue and "broken local link" in issue for issue in issues))
        self.assertTrue(
            any(issue and "local link escapes repository" in issue for issue in issues)
        )


if __name__ == "__main__":
    unittest.main()
