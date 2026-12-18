from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class ParsedPage:
    """Represents extracted text from a single page of a document."""

    page_number: int
    content: str
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class ParsedDocument:
    """Represents the full parsed output of a multi-format document."""

    filename: str
    file_type: str
    page_count: int
    pages: list[ParsedPage] = field(default_factory=list)


class DocumentParser(ABC):
    """Abstract interface for parsing multi-format documents while preserving page numbers."""

    @property
    @abstractmethod
    def supported_extensions(self) -> tuple[str, ...]:
        """File extensions supported by this parser (e.g., ('.pdf',))."""

    @abstractmethod
    def parse_bytes(self, content: bytes, filename: str) -> ParsedDocument:
        """Parse raw file bytes into structured pages."""

    @abstractmethod
    def parse_file(self, file_path: str) -> ParsedDocument:
        """Parse a document from a filesystem path into structured pages."""
