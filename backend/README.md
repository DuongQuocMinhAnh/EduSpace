# EduSpace Auth

Từ thư mục `backend`, tạo file `.env` cục bộ với hai biến `POSTGRES_PASSWORD` và `JWT_SECRET`. Tạo riêng từng giá trị bằng `python -c "import secrets; print(secrets.token_hex(32))"`. Giữ mật khẩu PostgreSQL cho các lần dùng lại volume.

Chạy `docker compose -f compose.yaml up --build`. API đợi PostgreSQL sẵn sàng và chạy Alembic trước khi khởi động. Cấu hình này chỉ chạy DB và API. Khi chạy cùng Compose của cả nhóm, dùng một bộ dịch vụ để tránh trùng cổng 8000.

Có thể chạy trực tiếp bằng PowerShell với Python 3.12 và SQLite:

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
$env:DATABASE_URL = "sqlite:///./eduspace.db"
$env:JWT_SECRET = python -c "import secrets; print(secrets.token_hex(32))"
.\.venv\Scripts\python -m alembic upgrade head
.\.venv\Scripts\python -m uvicorn app.main:app --reload
```

## Tích hợp Frontend

Dùng `VITE_API_URL=http://localhost:8000/api/v1`. Swagger ở http://localhost:8000/docs. Healthcheck ở `GET /health`.

| HTTP | JSON hoặc header | Kết quả |
|---|---|---|
| POST /api/v1/auth/register | email, full_name, password (8–1024 ký tự) | 201 hồ sơ, 409 trùng email |
| POST /api/v1/auth/login | email, password | 200 access_token và token_type bearer, 401 khi sai hoặc bị khóa |
| GET /api/v1/auth/me | Authorization: Bearer <token> | 200 hồ sơ, 401 nếu token không hợp lệ hoặc tài khoản bị khóa |

Hồ sơ gồm id (UUID), email, full_name, avatar_url, is_active và created_at. Lỗi dùng trường `detail`. Các đường dẫn cũ `/auth/*` vẫn hoạt động để hỗ trợ chuyển đổi.
