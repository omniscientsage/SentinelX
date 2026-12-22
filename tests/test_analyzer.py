from src.analyzer import analyze_url


def test_analyze_url():
    result = analyze_url("https://example.com")

    assert result["url"] == "https://example.com"
    assert result["features"]["hostname"] == "example.com"
    assert result["risk"]["level"] in ["Low", "Medium", "High"]
    assert 0 <= result["risk"]["score"] <= 100