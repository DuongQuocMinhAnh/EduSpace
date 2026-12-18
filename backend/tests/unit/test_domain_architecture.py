import ast
import sys
import unittest
from pathlib import Path

from app.domain.interfaces import (
    AIService,
    DocumentParser,
    DocumentRepository,
    MessageRepository,
    TodoTaskRepository,
    UserRepository,
    VectorStore,
    WorkspaceRepository,
)


class TestDomainArchitecture(unittest.TestCase):
    """Ensure the Domain layer has zero dependencies on external libraries or outer layers."""

    def test_domain_uses_only_stdlib_and_domain_imports(self) -> None:
        domain_dir = Path(__file__).resolve().parents[2] / "app" / "domain"
        py_files = list(domain_dir.rglob("*.py"))
        self.assertGreater(len(py_files), 0)

        violations: list[str] = []
        for py_file in py_files:
            tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        top_pkg = alias.name.split(".")[0]
                        if top_pkg not in sys.stdlib_module_names and not alias.name.startswith("app.domain"):
                            violations.append(f"{py_file.name}: import {alias.name}")
                elif isinstance(node, ast.ImportFrom) and node.module:
                    top_pkg = node.module.split(".")[0]
                    if top_pkg not in sys.stdlib_module_names and not node.module.startswith("app.domain"):
                        violations.append(f"{py_file.name}: from {node.module}")

        self.assertEqual(
            violations,
            [],
            f"Domain layer must not depend on external packages or outer layers: {violations}",
        )

    def test_interfaces_are_abstract(self) -> None:
        abstract_classes = [
            UserRepository,
            WorkspaceRepository,
            DocumentRepository,
            MessageRepository,
            TodoTaskRepository,
            DocumentParser,
            VectorStore,
            AIService,
        ]
        for cls in abstract_classes:
            with self.assertRaises(TypeError):
                cls()  # type: ignore[abstract]


if __name__ == "__main__":
    unittest.main()
