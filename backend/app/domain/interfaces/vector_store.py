from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any
from uuid import UUID


@dataclass(frozen=True)
class VectorChunk:
    """Represents a text chunk stored in a workspace-isolated vector collection."""

    chunk_id: str
    workspace_id: UUID
    document_id: UUID
    document_name: str
    page_number: int
    content: str
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class VectorSearchResult:
    """Represents a similarity search hit from the vector store."""

    chunk: VectorChunk
    score: float


class VectorStore(ABC):
    """Abstract interface for workspace-isolated vector storage and retrieval."""

    @abstractmethod
    async def upsert_chunks(self, workspace_id: UUID, chunks: list[VectorChunk]) -> None:
        """Insert or update document chunks in the workspace's vector collection."""

    @abstractmethod
    async def search(
        self,
        workspace_id: UUID,
        query: str,
        top_k: int = 5,
    ) -> list[VectorSearchResult]:
        """Retrieve the top-k most relevant chunks for a query within a workspace."""

    @abstractmethod
    async def delete_by_document(self, workspace_id: UUID, document_id: UUID) -> None:
        """Remove all vector chunks belonging to a specific document."""

    @abstractmethod
    async def delete_by_workspace(self, workspace_id: UUID) -> None:
        """Remove the entire vector collection for a workspace."""
