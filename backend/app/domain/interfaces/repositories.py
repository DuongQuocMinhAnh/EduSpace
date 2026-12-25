from abc import ABC, abstractmethod
from uuid import UUID

from app.domain.entities import (
    Document,
    Message,
    TodoStatus,
    TodoTask,
    User,
    Workspace,
    WorkspaceMember,
)


class UserRepository(ABC):
    """Abstract repository interface for User persistence."""

    @abstractmethod
    async def get_by_id(self, user_id: UUID) -> User | None:
        """Retrieve a user by their unique ID."""

    @abstractmethod
    async def get_by_email(self, email: str) -> User | None:
        """Retrieve a user by their email address."""

    @abstractmethod
    async def create(self, user: User) -> User:
        """Persist a new user."""

    @abstractmethod
    async def update(self, user: User) -> User:
        """Update an existing user."""


class WorkspaceRepository(ABC):
    """Abstract repository interface for Workspace and Member persistence."""

    @abstractmethod
    async def get_by_id(self, workspace_id: UUID) -> Workspace | None:
        """Retrieve a workspace by ID."""

    @abstractmethod
    async def list_by_user(self, user_id: UUID) -> list[Workspace]:
        """List all workspaces that a user belongs to."""

    @abstractmethod
    async def create(self, workspace: Workspace) -> Workspace:
        """Create a new workspace."""

    @abstractmethod
    async def update(self, workspace: Workspace) -> Workspace:
        """Update workspace details."""

    @abstractmethod
    async def delete(self, workspace_id: UUID) -> None:
        """Delete a workspace."""

    @abstractmethod
    async def add_member(self, member: WorkspaceMember) -> WorkspaceMember:
        """Add a member to a workspace."""

    @abstractmethod
    async def get_member(self, workspace_id: UUID, user_id: UUID) -> WorkspaceMember | None:
        """Get a user's membership record in a workspace."""

    @abstractmethod
    async def list_members(self, workspace_id: UUID) -> list[WorkspaceMember]:
        """List all members of a workspace."""

    @abstractmethod
    async def remove_member(self, workspace_id: UUID, user_id: UUID) -> None:
        """Remove a member from a workspace."""


class DocumentRepository(ABC):
    """Abstract repository interface for Document metadata persistence."""

    @abstractmethod
    async def get_by_id(self, document_id: UUID) -> Document | None:
        """Retrieve a document by ID."""

    @abstractmethod
    async def list_by_workspace(self, workspace_id: UUID) -> list[Document]:
        """List all documents belonging to a workspace."""

    @abstractmethod
    async def create(self, document: Document) -> Document:
        """Save metadata for a newly uploaded document."""

    @abstractmethod
    async def update(self, document: Document) -> Document:
        """Update document status or metadata."""

    @abstractmethod
    async def delete(self, document_id: UUID) -> None:
        """Delete a document record."""


class MessageRepository(ABC):
    """Abstract repository interface for chat Message persistence."""

    @abstractmethod
    async def get_by_id(self, message_id: UUID) -> Message | None:
        """Retrieve a message by ID."""

    @abstractmethod
    async def list_by_workspace(
        self,
        workspace_id: UUID,
        limit: int = 50,
        offset: int = 0,
    ) -> list[Message]:
        """List messages in a workspace ordered chronologically."""

    @abstractmethod
    async def create(self, message: Message) -> Message:
        """Persist a new chat or AI message."""


class TodoTaskRepository(ABC):
    """Abstract repository interface for TodoTask persistence."""

    @abstractmethod
    async def get_by_id(self, task_id: UUID) -> TodoTask | None:
        """Retrieve a todo task by ID."""

    @abstractmethod
    async def list_by_workspace(
        self,
        workspace_id: UUID,
        status: TodoStatus | None = None,
    ) -> list[TodoTask]:
        """List todo tasks in a workspace, optionally filtered by status."""

    @abstractmethod
    async def create(self, task: TodoTask) -> TodoTask:
        """Create a new todo task."""

    @abstractmethod
    async def update(self, task: TodoTask) -> TodoTask:
        """Update an existing todo task."""

    @abstractmethod
    async def delete(self, task_id: UUID) -> None:
        """Delete a todo task."""
