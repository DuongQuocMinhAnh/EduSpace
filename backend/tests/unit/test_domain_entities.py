import unittest
from uuid import uuid4

from app.domain.entities import (
    Citation,
    Document,
    DocumentStatus,
    Message,
    SenderType,
    TodoPriority,
    TodoStatus,
    TodoTask,
    User,
    Workspace,
    WorkspaceMember,
    WorkspaceRole,
)


class TestDomainEntities(unittest.TestCase):
    def test_user_lifecycle(self) -> None:
        user = User(email="minhanh@eduspace.vn", full_name="Minh Anh", hashed_password="secret")
        self.assertTrue(user.is_active)

        user.update_profile(full_name="Minh Anh Nguyen", avatar_url="https://example.com/a.png")
        self.assertEqual(user.full_name, "Minh Anh Nguyen")
        self.assertEqual(user.avatar_url, "https://example.com/a.png")

        user.deactivate()
        self.assertFalse(user.is_active)

    def test_workspace_and_member_permissions(self) -> None:
        owner_id = uuid4()
        member_id = uuid4()
        ws = Workspace(name="AI Study Group", owner_id=owner_id)
        ws.rename("EduSpace Core Team")
        self.assertEqual(ws.name, "EduSpace Core Team")

        owner_membership = WorkspaceMember(
            workspace_id=ws.id,
            user_id=owner_id,
            role=WorkspaceRole.OWNER,
        )
        regular_membership = WorkspaceMember(
            workspace_id=ws.id,
            user_id=member_id,
            role=WorkspaceRole.MEMBER,
        )
        self.assertTrue(owner_membership.can_manage_workspace())
        self.assertFalse(regular_membership.can_manage_workspace())

    def test_document_status_transitions(self) -> None:
        doc = Document(
            workspace_id=uuid4(),
            uploader_id=uuid4(),
            filename="syllabus.pdf",
            file_type="application/pdf",
            file_path="/uploads/syllabus.pdf",
            file_size=1024,
        )
        self.assertEqual(doc.status, DocumentStatus.PENDING)

        doc.mark_processing()
        self.assertEqual(doc.status, DocumentStatus.PROCESSING)

        doc.mark_indexed(page_count=12)
        self.assertEqual(doc.status, DocumentStatus.INDEXED)
        self.assertEqual(doc.page_count, 12)

        doc.mark_failed()
        self.assertEqual(doc.status, DocumentStatus.FAILED)

    def test_message_and_citation(self) -> None:
        doc_id = uuid4()
        citation = Citation(
            document_id=doc_id,
            document_name="lecture_01.pdf",
            page_number=5,
            excerpt="Clean Architecture separates domain from infrastructure.",
            score=0.92,
        )
        user_msg = Message(
            workspace_id=uuid4(),
            sender_id=uuid4(),
            sender_type=SenderType.USER,
            content="@AI summarize page 5 please",
        )
        ai_msg = Message(
            workspace_id=user_msg.workspace_id,
            sender_type=SenderType.AI,
            content="Summary from lecture_01.pdf",
            citations=[citation],
        )

        self.assertTrue(user_msg.mentions_ai())
        self.assertFalse(ai_msg.mentions_ai())
        self.assertEqual(len(ai_msg.citations), 1)
        self.assertEqual(ai_msg.citations[0].page_number, 5)

    def test_todo_task_actions(self) -> None:
        creator_id = uuid4()
        assignee_id = uuid4()
        task = TodoTask(
            workspace_id=uuid4(),
            title="Review RAG pipeline",
            created_by=creator_id,
        )
        self.assertEqual(task.status, TodoStatus.TODO)
        self.assertEqual(task.priority, TodoPriority.MEDIUM)

        task.assign_to(assignee_id)
        self.assertEqual(task.assignee_id, assignee_id)

        task.mark_done()
        self.assertEqual(task.status, TodoStatus.DONE)


if __name__ == "__main__":
    unittest.main()
