from src.url_features import extract_url_features
from src.risk_engine import calculate_risk


def analyze_url(url):
    features = extract_url_features(url)
    risk = calculate_risk(features)

    return {
        "url": url,
        "features": features,
        "risk": risk
    }