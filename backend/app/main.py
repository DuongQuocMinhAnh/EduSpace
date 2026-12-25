from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.api.auth import router as auth_router


def create_app() -> FastAPI:
    """Khởi tạo ứng dụng FastAPI, cấu hình CORS và đăng ký các router."""
    settings = get_settings()

    application = FastAPI(
        title=settings.app_name,
        debug=settings.debug,
    )

    # Cho phép Frontend gọi API theo danh sách domain cấu hình trong .env
    if settings.cors_origins:
        application.add_middleware(
            CORSMiddleware,
            allow_origins=settings.cors_origins,
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )

    @application.exception_handler(RequestValidationError)
    async def validation_error(request, exc):
        # Không trả lại mật khẩu hoặc nội dung request trong lỗi validation.
        errors = [
            {key: error[key] for key in ("loc", "msg", "type")}
            for error in exc.errors()
        ]
        return JSONResponse(status_code=422, content={"detail": errors})

    application.include_router(auth_router, prefix="/api/v1")
    application.include_router(auth_router, include_in_schema=False)

    # Endpoint kiểm tra trạng thái sống của server
    @application.get("/health", tags=["health"])
    def health() -> dict[str, str]:
        return {"status": "ok"}

    return application


app = create_app()
