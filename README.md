# EduSpace

Nền tảng không gian học tập và làm việc cộng tác tích hợp AI RAG, trình xem tài liệu PDF, chat nhóm thời gian thực (`@AI`) và quản lý công việc (To-Do).

## Kiến trúc hệ thống

### Backend (`backend/`)
Xây dựng theo mô hình **Clean Architecture 4 lớp** với FastAPI, WebSocket và AI RAG:
1. **Domain (`app/domain/`)**: Entities (`User`, `Workspace`, `WorkspaceMember`, `Document`, `Message`, `Citation`, `TodoTask`), Enums, Exceptions và Abstract Interfaces (`repositories`, `document_parser`, `vector_store`, `ai_service`). Không phụ thuộc bất kỳ thư viện ngoài nào.
2. **Application (`app/application/`)**: Use Cases (`AskAIRag`, `ExtractTodos`, `UploadDoc`), DTOs (Pydantic).
3. **Infrastructure (`app/infrastructure/`)**: PostgreSQL Models (SQLAlchemy + Alembic), Vector Repository (ChromaDB), PyMuPDF Parser, Gemini AI, JWT Authentication.
4. **API / Presentation (`app/api/`)**: FastAPI REST Routers, WebSocket Chat Manager (`@AI`), DI Dependencies, Exception Handlers.

### Frontend (`frontend/`)
Giao diện Web đa cột xây dựng bằng **React + TypeScript + Tailwind CSS**:
- `src/types/`: TypeScript Interfaces (`Document`, `ChatMessage`, `Citation`, `TodoTask`).
- `src/services/`: `api_client.ts` (Axios + JWT + ProblemDetails) và `ws_client.ts` (WebSocket realtime).
- `src/components/`: `FolderTree`, `PDFViewer` (`react-pdf`), `GroupChatBox` (`@AI`), `TodoBoard`.
- `src/pages/`: `Login`, `WorkspaceDashboard` (Không gian làm việc hợp nhất).

## Cấu trúc thư mục

```text
EduSpace/
├── .github/workflows/ci.yml   # CI: ruff lint, pytest (unit + integration) & Docker build
├── backend/                   # FastAPI + WebSocket + AI RAG
│   ├── app/                   # Clean Architecture (domain, application, infrastructure, api)
│   ├── tests/                 # Unit tests & Integration tests
│   ├── Dockerfile
│   ├── pyproject.toml         # Cấu hình pytest & ruff
│   └── requirements.txt
├── frontend/                  # React + TypeScript + Tailwind CSS
│   ├── src/                   # types, services, components, pages
│   ├── Dockerfile
│   └── package.json
├── docs/                      # Tài liệu kiến trúc, hợp đồng API & thiết kế RAG
├── docker-compose.yml         # Khởi chạy đồng thời: db (PostgreSQL), api (FastAPI), ui (React)
├── .env.example               # Mẫu biến môi trường
└── README.md
```

## Công nghệ sử dụng

- **Backend**: Python 3.12, FastAPI, Uvicorn, WebSockets, SQLAlchemy, Alembic, PostgreSQL, ChromaDB, Gemini AI, PyMuPDF, PyJWT.
- **Frontend**: React, TypeScript, Tailwind CSS, Axios, Zustand, `react-pdf`, `lucide-react`.
- **DevOps**: Docker, Docker Compose, GitHub Actions.

## Hướng dẫn cài đặt & chạy dự án

### 1. Cấu hình biến môi trường
Sao chép file `.env.example` thành `.env` và điền các giá trị cần thiết:
```bash
cp .env.example .env
```
Các biến môi trường chính:
- `DATABASE_URL`: Chuỗi kết nối PostgreSQL.
- `JWT_SECRET`: Khóa bí mật ký token JWT (tối thiểu 32 ký tự).
- `GEMINI_API_KEY`: API Key cho Gemini AI.

### 2. Chạy bằng Docker Compose (Khuyến nghị)
Khởi chạy đồng thời Database (`db`), Backend (`api`) và Frontend (`ui`):
```bash
docker compose up --build
```

### 3. Chạy kiểm thử (Backend)
```bash
cd backend
pytest tests/unit -v
pytest tests/integration -v
```
