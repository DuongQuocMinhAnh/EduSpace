# EduSpace

Nền tảng không gian học tập và làm việc cộng tác tích hợp AI RAG, trình xem tài liệu PDF, chat nhóm thời gian thực (`@AI`) và quản lý công việc (To-Do).

## Kiến trúc hệ thống

### Backend (`backend/`)
Xây dựng theo mô hình **Clean Architecture 4 lớp** với FastAPI, WebSocket và AI RAG:
1. **Domain (`src/domain/`)**: Entities (`User`, `Workspace`, `Document`, `Message`, `TodoTask`), Enums, Exceptions.
2. **Application (`src/application/`)**: Use Cases (`AskAIRag`, `ExtractTodos`, `UploadDoc`), Repository & AI Interfaces, DTOs (Pydantic).
3. **Infrastructure (`src/infrastructure/`)**: PostgreSQL Models (SQLAlchemy + Alembic), Vector Repository (ChromaDB / Qdrant), PyMuPDF Parser, LlamaIndex / Gemini AI, JWT Authentication.
4. **Presentation (`src/presentation/`)**: FastAPI REST Routers, WebSocket Chat Manager (`@AI`), DI Container, Exception Handlers.

### Frontend (`frontend/`)
Giao diện Web đa cột xây dựng bằng **React + TypeScript + Tailwind CSS**:
- `src/domain/`: TypeScript Interfaces (`Document`, `ChatMessage`, `Citation`, `TodoTask`).
- `src/services/`: `api_client.ts` (Axios + JWT + ProblemDetails) và `ws_client.ts` (WebSocket realtime).
- `src/store/`: Zustand quản lý trạng thái phòng chat, file đang mở và trang PDF cần nhảy tới.
- `src/components/`: `FolderTree`, `PDFViewer` (`react-pdf`), `GroupChatBox` (`@AI`), `TodoBoard`.
- `src/pages/`: `Login`, `WorkspaceDashboard` (Không gian làm việc hợp nhất).

## Cấu trúc thư mục

```text
eduspace/
├── .github/workflows/ci.yml   # CI: pytest (unit + integration), lint & build Docker
├── backend/                   # FastAPI + WebSocket + AI RAG
│   ├── alembic/               # Migration database
│   ├── src/                   # Clean Architecture (domain, application, infrastructure, presentation)
│   ├── tests/                 # Unit tests & Integration tests
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/                  # React + TypeScript + Tailwind CSS
│   ├── src/                   # domain, services, store, components, pages
│   ├── Dockerfile
│   └── package.json
├── docker-compose.yml         # Khởi chạy đồng thời: db (PostgreSQL), api (FastAPI), ui (React)
├── .env.example               # Mẫu biến môi trường
└── README.md
```

## Công nghệ sử dụng

- **Backend**: Python, FastAPI, Uvicorn, WebSockets, SQLAlchemy, Alembic, PostgreSQL, ChromaDB/Qdrant, LlamaIndex, Gemini AI, PyMuPDF, PyJWT.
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
- `JWT_SECRET`: Khóa bí mật ký token JWT.
- `GEMINI_API_KEY`: API Key cho Gemini AI.

### 2. Chạy bằng Docker Compose (Khuyến nghị)
Khởi chạy đồng thời Database (`db`), Backend (`api`) và Frontend (`ui`):
```bash
docker-compose up --build
```

### 3. Chạy kiểm thử (Backend)
```bash
cd backend
pytest tests/unit
pytest tests/integration
```

Nền tảng không gian học tập và làm việc cộng tác tích hợp AI RAG, trình xem tài liệu PDF, chat nhóm thời gian thực (`@AI`) và quản lý công việc (To-Do).

## Kiến trúc hệ thống

### Backend (`backend/`)
Xây dựng theo mô hình **Clean Architecture 4 lớp** với FastAPI, WebSocket và AI RAG:
1. **Domain (`src/domain/`)**: Entities (`User`, `Workspace`, `Document`, `Message`, `TodoTask`), Enums, Exceptions.
2. **Application (`src/application/`)**: Use Cases (`AskAIRag`, `ExtractTodos`, `UploadDoc`), Repository & AI Interfaces, DTOs (Pydantic).
3. **Infrastructure (`src/infrastructure/`)**: PostgreSQL Models (SQLAlchemy + Alembic), Vector Repository (ChromaDB / Qdrant), PyMuPDF Parser, LlamaIndex / Gemini AI, JWT Authentication.
4. **Presentation (`src/presentation/`)**: FastAPI REST Routers, WebSocket Chat Manager (`@AI`), DI Container, Exception Handlers.

### Frontend (`frontend/`)
Giao diện Web đa cột xây dựng bằng **React + TypeScript + Tailwind CSS**:
- `src/domain/`: TypeScript Interfaces (`Document`, `ChatMessage`, `Citation`, `TodoTask`).
- `src/services/`: `api_client.ts` (Axios + JWT + ProblemDetails) và `ws_client.ts` (WebSocket realtime).
- `src/store/`: Zustand quản lý trạng thái phòng chat, file đang mở và trang PDF cần nhảy tới.
- `src/components/`: `FolderTree`, `PDFViewer` (`react-pdf`), `GroupChatBox` (`@AI`), `TodoBoard`.
- `src/pages/`: `Login`, `WorkspaceDashboard` (Không gian làm việc hợp nhất).

## Cấu trúc thư mục

```text
eduspace/
├── .github/workflows/ci.yml   # CI: pytest (unit + integration), lint & build Docker
├── backend/                   # FastAPI + WebSocket + AI RAG
│   ├── alembic/               # Migration database
│   ├── src/                   # Clean Architecture (domain, application, infrastructure, presentation)
│   ├── tests/                 # Unit tests & Integration tests
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/                  # React + TypeScript + Tailwind CSS
│   ├── src/                   # domain, services, store, components, pages
│   ├── Dockerfile
│   └── package.json
├── docker-compose.yml         # Khởi chạy đồng thời: db (PostgreSQL), api (FastAPI), ui (React)
├── .env.example               # Mẫu biến môi trường
└── README.md
```

## Công nghệ sử dụng

- **Backend**: Python, FastAPI, Uvicorn, WebSockets, SQLAlchemy, Alembic, PostgreSQL, ChromaDB/Qdrant, LlamaIndex, Gemini AI, PyMuPDF, PyJWT.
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
- `JWT_SECRET`: Khóa bí mật ký token JWT.
- `GEMINI_API_KEY`: API Key cho Gemini AI.

### 2. Chạy bằng Docker Compose (Khuyến nghị)
Khởi chạy đồng thời Database (`db`), Backend (`api`) và Frontend (`ui`):
```bash
docker-compose up --build
```

### 3. Chạy kiểm thử (Backend)
```bash
cd backend
pytest tests/unit
pytest tests/integration
```
