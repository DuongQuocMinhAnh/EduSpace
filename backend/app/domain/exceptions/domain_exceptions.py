from typing import Any


class DomainException(Exception):
    """Base exception for all business/domain rule violations."""

    def __init__(
        self,
        message: str,
        code: str = "DOMAIN_ERROR",
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.code = code
        self.details = details or {}


class EntityNotFoundError(DomainException):
    """Raised when a requested domain entity cannot be found."""

    def __init__(
        self,
        entity_name: str,
        identifier: Any,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message=f"{entity_name} with identifier '{identifier}' was not found.",
            code="ENTITY_NOT_FOUND",
            details=details or {"entity": entity_name, "id": str(identifier)},
        )


class PermissionDeniedError(DomainException):
    """Raised when an actor lacks permission to perform an operation."""

    def __init__(
        self,
        message: str = "You do not have permission to perform this action.",
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message=message, code="PERMISSION_DENIED", details=details)


class DocumentParseError(DomainException):
    """Raised when a document cannot be parsed or its format is invalid."""

    def __init__(
        self,
        message: str = "Failed to parse document content.",
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message=message, code="DOCUMENT_PARSE_ERROR", details=details)


class UnsupportedDocumentFormatError(DocumentParseError):
    """Raised when an uploaded file format is not supported by any parser."""

    def __init__(self, file_extension: str) -> None:
        super().__init__(
            message=f"Document format '{file_extension}' is not supported.",
            details={"extension": file_extension},
        )
        self.code = "UNSUPPORTED_DOCUMENT_FORMAT"


class DuplicateEntityError(DomainException):
    """Raised when attempting to create a duplicate entity."""

    def __init__(
        self,
        entity_name: str,
        field: str,
        value: Any,
    ) -> None:
        super().__init__(
            message=f"{entity_name} with {field} '{value}' already exists.",
            code="DUPLICATE_ENTITY",
            details={"entity": entity_name, "field": field, "value": str(value)},
        )


class DomainValidationError(DomainException):
    """Raised when domain invariants or validation rules fail."""

    def __init__(
        self,
        message: str,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message=message, code="DOMAIN_VALIDATION_ERROR", details=details)


class AuthenticationError(DomainException):
    """Raised when authentication credentials are invalid or expired."""

    def __init__(
        self,
        message: str = "Invalid authentication credentials.",
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message=message, code="AUTHENTICATION_ERROR", details=details)


class AIServiceError(DomainException):
    """Raised when the external AI/RAG provider fails to respond properly."""

    def __init__(
        self,
        message: str = "AI service failed to generate a response.",
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message=message, code="AI_SERVICE_ERROR", details=details)
