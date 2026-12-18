# EduSpace — Tài liệu Chốt Hợp đồng Dữ liệu & Nghiên cứu AI RAG (Tuần 1)

Tài liệu tổng hợp phục vụ mục tiêu **Thứ 6 (18/12)** và **Thứ 7 (19/12)** trong kế hoạch Tuần 1:
1. Chuẩn hóa đường dẫn API & Hợp đồng dữ liệu Tuần 1 (đối chiếu giữa `feat/setup-domain`, `feat/data-contracts` và `feat/be-auth-db`).
2. Thiết kế cấu trúc bóc tách PDF giữ số trang (`PyMuPDF`) & phân tách kho vector theo nhóm (`ChromaDB`) cho Tuần 2–3.

---

## 1. Quy ước Đường dẫn API & Hợp đồng Dữ liệu Tuần 1

Mọi endpoint REST của hệ thống sử dụng prefix chuẩn `/api/v1` (khớp với `VITE_API_URL=http://localhost:8000/api/v1`).

| Nhóm chức năng | Method & Path | Request Payload | Response (`2xx`) | Ghi chú |
|---|---|---|---|---|
| Healthcheck | `GET /health` | — | `{ "status": "ok" }` | Không gắn prefix `/api/v1` |
| Đăng ký | `POST /api/v1/auth/register` | `{ email, full_name, password }` | `201`: `{ id, email, full_name, avatar_url, is_active, created_at }` | Email chuẩn hóa lowercase; mật khẩu `>= 8` ký tự |
| Đăng nhập | `POST /api/v1/auth/login` | `{ email, password }` | `200`: `{ access_token, token_type: "bearer" }` | Sai thông tin trả `401` |
| Thông tin cá nhân | `GET /api/v1/auth/me` | Header `Authorization: Bearer <token>` | `200`: `{ id, email, full_name, avatar_url, is_active, created_at }` | Thiếu/hỏng token trả `401` |
| Tạo nhóm học tập | `POST /api/v1/workspaces` | `{ name, description? }` | `201`: `WorkspaceDTO` | Người tạo tự động là `owner` |
| Danh sách nhóm | `GET /api/v1/workspaces` | Header `Authorization` | `200`: `WorkspaceDTO[]` | Chỉ trả nhóm user là thành viên |
| Chi tiết nhóm | `GET /api/v1/workspaces/{workspace_id}` | Header `Authorization` | `200`: `WorkspaceDTO` | Không phải thành viên trả `403` |
| Tham gia / Thành viên | `POST /api/v1/workspaces/{workspace_id}/members` | `{ user_id, role? }` hoặc `invite_code` | `201`: `WorkspaceMemberDTO` | Role: `owner \| admin \| member` |

### Điểm cần đồng bộ khi tích hợp `feat/be-auth-db` vào `dev`
Qua rà soát nhánh `origin/feat/be-auth-db` (commit `c28216a`), cần thống nhất 4 điểm sau trước khi merge cuối tuần:
1. **Prefix `/api/v1`**: `feat/be-auth-db` hiện mount router tại `/auth/*` (`POST /auth/register`, `POST /auth/login`, `GET /auth/me`); cần gắn `prefix="/api/v1"` trong `create_app()` để khớp `VITE_API_URL`.
2. **Driver Database**: `feat/be-auth-db` dùng SQLAlchemy sync với `psycopg[binary]` (`postgresql+psycopg://...`). File `.env.example` và `docker-compose.yml` trên `feat/setup-domain` đã đồng bộ sẵn `postgresql+psycopg://...` và `CORS_ORIGINS`.
3. **ORM Model `User` vs Domain Entity `User`**: `feat/be-auth-db` đang có `id, email, full_name, password_hash, created_at`; giai đoạn tiếp theo cần bổ sung `avatar_url`, `is_active`, `updated_at` và implement `UserRepository` trong `app/infrastructure/db/`.
4. **Định dạng lỗi thống nhất (RFC 7807 / ProblemDetails hoặc FastAPI detail)**: Thống nhất giữa Đinh Khoa (Backend) và Trí Thức (`feat/data-contracts` ở Frontend `api_client.ts`).

---

## 2. Nghiên cứu Lõi AI RAG (Chuẩn bị Tuần 2–3)

### 2.1. Bóc tách PDF giữ nguyên số trang gốc (`PyMuPDF` / `fitz`)
Interface chuẩn đã định nghĩa tại `backend/app/domain/interfaces/document_parser.py`:
- `ParsedPage(page_number: int, content: str, metadata: dict)`
- `ParsedDocument(filename: str, file_type: str, page_count: int, pages: list[ParsedPage])`

Nguyên tắc triển khai bằng PyMuPDF ở Tuần 2:
- Duyệt từng trang theo chỉ số `0..doc.page_count - 1`, lưu **`page_number = page_index + 1`** (1-based để khớp trực tiếp với trình xem PDF `react-pdf` trên Frontend).
- Loại bỏ khoảng trắng dư thừa nhưng **không gộp text xuyên ranh giới trang** trước khi chunking, đảm bảo mỗi `VectorChunk` luôn gắn chính xác một `page_number` gốc.
- Nếu chunking đoạn văn dài trong một trang, giữ nguyên `page_number` của trang đó cho tất cả chunk con (`chunk_index = 0, 1, ...`).

### 2.2. Phân tách kho Vector theo Nhóm học tập (`ChromaDB`)
Interface chuẩn đã định nghĩa tại `backend/app/domain/interfaces/vector_store.py`:
- `VectorChunk(chunk_id, workspace_id, document_id, document_name, page_number, content, metadata)`

Chiến lược cô lập dữ liệu giữa các nhóm học tập (Workspace Isolation):
- **Collection per Workspace**: Đặt tên collection theo mẫu `workspace_{workspace_id.hex}` (hợp lệ với quy tắc đặt tên collection của ChromaDB: 3–63 ký tự chữ/số/`_`/`-`, không dùng dấu hai chấm hay khoảng trắng).
- **Siêu dữ liệu bắt buộc cho mỗi chunk** lưu trong ChromaDB:
  ```json
  {
    "workspace_id": "<uuid-string>",
    "document_id": "<uuid-string>",
    "document_name": "Bai_giang_tuan_1.pdf",
    "page_number": 12,
    "chunk_index": 0
  }
  ```
- Nhờ lưu đồng thời `document_name` và `page_number` trong metadata, câu trả lời của `@AI` (`AIResponse`) tạo được `Citation(document_id, document_name, page_number, excerpt, score)` để người dùng bấm vào trích dẫn là `react-pdf` nhảy thẳng tới đúng trang tài liệu.
- Khi xóa tài liệu (`delete_by_document`) dùng `collection.delete(where={"document_id": str(document_id)})`; khi xóa nhóm (`delete_by_workspace`) xóa thẳng collection `workspace_{workspace_id.hex}`.
