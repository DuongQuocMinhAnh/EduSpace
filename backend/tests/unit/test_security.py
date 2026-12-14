import pytest
from jwt import InvalidTokenError

from app.infrastructure.security.passwords import hash_password, verify_password
from app.infrastructure.security.tokens import create_access_token, decode_access_token


def test_hash_password_produces_verifiable_hash():
    hashed = hash_password("correct horse battery staple")
    assert hashed != "correct horse battery staple"
    assert verify_password("correct horse battery staple", hashed) is True


def test_verify_password_wrong_password_returns_false():
    hashed = hash_password("correct horse battery staple")
    assert verify_password("wrong password", hashed) is False


def test_verify_password_malformed_hash_returns_false():
    assert verify_password("anything", "not-a-valid-hash") is False
    assert verify_password("anything", "") is False


def test_access_token_roundtrip():
    token = create_access_token("user-subject-1")
    payload = decode_access_token(token)
    assert payload["sub"] == "user-subject-1"


def test_decode_access_token_invalid_token_raises():
    with pytest.raises(InvalidTokenError):
        decode_access_token("not.a.valid.jwt")


def test_decode_access_token_expired_token_raises():
    token = create_access_token("user-subject-1", expires_minutes=-1)
    with pytest.raises(InvalidTokenError):
        decode_access_token(token)
