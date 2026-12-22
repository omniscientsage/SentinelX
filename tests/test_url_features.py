
import pytest
from src.url_features import validate_url


def test_valid_url():
    assert validate_url("https://example.com") == "https://example.com"


def test_url_without_scheme():
    assert validate_url("example.com") == "https://example.com"


def test_empty_url():
    with pytest.raises(ValueError):
        validate_url("")


def test_url_with_spaces():
    with pytest.raises(ValueError):
        validate_url("https://example .com")


def test_invalid_scheme():
    with pytest.raises(ValueError):
        validate_url("ftp://example.com")


def test_url_with_credentials():
    with pytest.raises(ValueError):
        validate_url("https://user:pass@example.com")


def test_invalid_domain():
    with pytest.raises(ValueError):
        validate_url("https://-invalid.com")


def test_invalid_port():
    with pytest.raises(ValueError):
        validate_url("https://example.com:99999")


def test_backslash_in_url():
    with pytest.raises(ValueError):
        validate_url("https://example.com\\login")


def test_missing_hostname():
    with pytest.raises(ValueError):
        validate_url("https://")


def test_valid_ip_address():
    assert validate_url("https://192.168.1.1") == "https://192.168.1.1"
