# Báo cáo công việc nhánh `feat/be-auth-db` (Backend - Đinh Khoa)

- **Ngày báo cáo:** Thứ Ba, ngày 15/12/2026
- **Nhánh làm việc:** `feat/be-auth-db`

## 1. Tóm tắt những gì đã làm
- **Nền tảng ứng dụng & cấu hình (`backend/app/core/`, `backend/app/main.py`, `.env.example`):**
  - Khởi tạo ứng dụng FastAPI, cấu hình CORS và endpoint kiểm tra `GET /health`.
  - Quản lý biến môi trường bằng `pydantic-settings` (`DATABASE_URL`, `JWT_SECRET`, `JWT_ALGORITHM`, `ACCESS_TOKEN_EXPIRE_MINUTES`, `CORS_ORIGINS`), tự chặn khóa JWT mặc định khi chạy `production`.
  - Hỗ trợ cả **PostgreSQL** (mặc định) và **SQLite** (khi chạy local/test).
- **Cơ sở dữ liệu & Migration (`backend/app/infrastructure/db/`, `backend/alembic/`):**
  - Thiết lập SQLAlchemy 2.0 (`Base`, `engine`, `SessionLocal`, `get_db`).
  - Tạo ORM model `User` (bảng `users`: `id` UUID, `email` unique + index, `full_name`, `password_hash`, `created_at`).
  - Cấu hình **Alembic** (`alembic.ini`, `alembic/env.py`) và tạo migration khởi tạo bảng `users` (`0001_create_users_table.py`).
- **Bảo mật & API Xác thực (`backend/app/infrastructure/security/`, `backend/app/api/`):**
  - Băm và kiểm tra mật khẩu bằng **Argon2id** (`argon2-cffi`).
  - Cấp và xác thực JWT Bearer token bằng **PyJWT**.
  - Xây dựng 3 endpoint:
    - `POST /auth/register`: Đăng ký tài khoản (chuẩn hóa email chữ thường, mật khẩu >= 8 ký tự, trùng email trả `409`, không trả `password_hash`).
    - `POST /auth/login`: Đăng nhập, trả `access_token` (`bearer`).
    - `GET /auth/me`: Lấy thông tin tài khoản hiện tại qua Bearer token.
- **Kiểm thử & Comment (`backend/tests/`):**
  - Viết 6 unit test (Argon2id + JWT) và 10 integration test (`/health`, `/auth/register`, `/auth/login`, `/auth/me`).
  - Bổ sung comment tiếng Việt ngắn gọn trong mã nguồn để dễ review.

## 2. Danh sách các commit trên nhánh `feat/be-auth-db`
| Commit | Nội dung |
|---|---|
| `f29710e` | `feat(backend): add application and database foundation` — Dựng FastAPI, config, SQLAlchemy, model `User`, `.env.example`, `requirements.txt` |
| `95435f8` | `feat(auth): add registration login and bearer token` — Thêm Argon2id, JWT, dependency xác thực và các API `/auth/*` |
| `b0413fb` | `chore: remove generated Python bytecode` — Xóa file `.pyc` phát sinh |
| `52f2251` | `fix(auth): align auth API with UUID User model and PyJWT` — Đồng bộ API Auth với `User` (UUID, `password_hash`), PyJWT, gắn `auth_router` vào `main.py`, thêm `.gitignore` |
| `f6065d5` | `feat(db): configure Alembic and add initial users migration` — Cấu hình Alembic và migration khởi tạo bảng `users` |
| `ae026a7` | `test(auth): add unit and integration tests for security and auth API` — Thêm bộ unit test & integration test bằng Pytest |
| `80290d0` | `docs(backend): add concise Vietnamese comments for team review` — Thêm comment tiếng Việt ngắn gọn vào các file Backend & Alembic |

## 3. Kết quả kiểm tra
- `alembic upgrade head` & `alembic downgrade base` (SQLite): **PASS**
- `pytest tests/unit` & `pytest tests/integration`: **16/16 PASSED**

## 4. Hướng dẫn chạy nhanh để kiểm tra
```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt pytest httpx

# Chạy migration (ví dụ với SQLite local)
set DATABASE_URL=sqlite:///./eduspace.db
alembic upgrade head

# Chạy server
uvicorn app.main:app --reload

# Chạy kiểm thử
pytest tests -v
```
