from abc import ABC, abstractmethod
from dataclasses import dataclass, field

from app.domain.entities import Citation, Message, TodoPriority
from app.domain.interfaces.vector_store import VectorSearchResult


@dataclass(frozen=True)
class AIResponse:
    """Structured output returned by the AI RAG service."""

    answer: str
    citations: list[Citation] = field(default_factory=list)


@dataclass(frozen=True)
class ExtractedTodo:
    """Structured to-do candidate extracted by AI from chat or document context."""

    title: str
    description: str | None = None
    priority: TodoPriority = TodoPriority.MEDIUM


class AIService(ABC):
    """Abstract interface for LLM / RAG reasoning and task extraction."""

    @abstractmethod
    async def generate_rag_answer(
        self,
        question: str,
        context_chunks: list[VectorSearchResult],
        chat_history: list[Message] | None = None,
    ) -> AIResponse:
        """Generate a grounded answer with page-level citations from retrieved chunks."""

    @abstractmethod
    async def extract_todos(
        self,
        messages: list[Message],
    ) -> list[ExtractedTodo]:
        """Extract actionable to-do tasks from recent workspace messages."""
