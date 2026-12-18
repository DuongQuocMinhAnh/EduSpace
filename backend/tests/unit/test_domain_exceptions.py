import unittest

from app.domain.exceptions import (
    AIServiceError,
    AuthenticationError,
    DocumentParseError,
    DomainException,
    DomainValidationError,
    DuplicateEntityError,
    EntityNotFoundError,
    PermissionDeniedError,
    UnsupportedDocumentFormatError,
)


class TestDomainExceptions(unittest.TestCase):
    def test_entity_not_found_error(self) -> None:
        err = EntityNotFoundError("User", "123")
        self.assertIsInstance(err, DomainException)
        self.assertEqual(err.code, "ENTITY_NOT_FOUND")
        self.assertIn("User", err.message)

    def test_permission_denied_error(self) -> None:
        err = PermissionDeniedError()
        self.assertIsInstance(err, DomainException)
        self.assertEqual(err.code, "PERMISSION_DENIED")

    def test_document_parse_and_unsupported_format_errors(self) -> None:
        parse_err = DocumentParseError("Corrupted PDF")
        self.assertEqual(parse_err.code, "DOCUMENT_PARSE_ERROR")

        fmt_err = UnsupportedDocumentFormatError(".exe")
        self.assertIsInstance(fmt_err, DocumentParseError)
        self.assertEqual(fmt_err.code, "UNSUPPORTED_DOCUMENT_FORMAT")
        self.assertEqual(fmt_err.details["extension"], ".exe")

    def test_other_domain_exceptions(self) -> None:
        self.assertEqual(DuplicateEntityError("User", "email", "a@b.com").code, "DUPLICATE_ENTITY")
        self.assertEqual(DomainValidationError("Invalid title").code, "DOMAIN_VALIDATION_ERROR")
        self.assertEqual(AuthenticationError().code, "AUTHENTICATION_ERROR")
        self.assertEqual(AIServiceError().code, "AI_SERVICE_ERROR")


if __name__ == "__main__":
    unittest.main()
