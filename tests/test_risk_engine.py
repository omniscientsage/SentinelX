
from src.risk_engine import calculate_risk


def test_low_risk_url():
    features = {
        "uses_ip_address": False,
        "uses_https": True,
        "url_length": 20,
        "subdomain_count": 0,
        "has_at_symbol": False,
        "has_suspicious_words": False
    }

    result = calculate_risk(features)

    assert result["score"] == 0
    assert result["level"] == "Low"


def test_high_risk_url():
    features = {
        "uses_ip_address": True,
        "uses_https": False,
        "url_length": 100,
        "subdomain_count": 4,
        "has_at_symbol": True,
        "has_suspicious_words": True
    }

    result = calculate_risk(features)

    assert result["score"] == 100
    assert result["level"] == "High"


def test_medium_risk_url():
    features = {
        "uses_ip_address": False,
        "uses_https": False,
        "url_length": 80,
        "subdomain_count": 0,
        "has_at_symbol": False,
        "has_suspicious_words": False
    }

    result = calculate_risk(features)

    assert result["score"] == 25
    assert result["level"] == "Low"
