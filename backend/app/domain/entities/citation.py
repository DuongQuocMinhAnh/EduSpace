from dataclasses import dataclass, field
from uuid import UUID, uuid4


@dataclass(frozen=True)
class Citation:
    """Domain entity/value object representing a source citation from a document."""

    document_id: UUID
    document_name: str
    page_number: int
    excerpt: str
    score: float = 0.0
    id: UUID = field(default_factory=uuid4)
