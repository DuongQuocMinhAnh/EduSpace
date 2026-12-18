from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from uuid import UUID, uuid4


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


class DocumentStatus(StrEnum):
    """Processing status of an uploaded document in the RAG pipeline."""

    PENDING = "pending"
    PROCESSING = "processing"
    INDEXED = "indexed"
    FAILED = "failed"


@dataclass
class Document:
    """Core domain entity representing a study document (e.g., PDF, DOCX)."""

    workspace_id: UUID
    uploader_id: UUID
    filename: str
    file_type: str
    file_path: str
    file_size: int = 0
    page_count: int = 0
    status: DocumentStatus = DocumentStatus.PENDING
    id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(default_factory=_utc_now)
    updated_at: datetime = field(default_factory=_utc_now)

    def mark_processing(self) -> None:
        self.status = DocumentStatus.PROCESSING
        self.updated_at = _utc_now()

    def mark_indexed(self, page_count: int) -> None:
        self.page_count = page_count
        self.status = DocumentStatus.INDEXED
        self.updated_at = _utc_now()

    def mark_failed(self) -> None:
        self.status = DocumentStatus.FAILED
        self.updated_at = _utc_now()
