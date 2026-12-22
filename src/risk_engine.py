
def calculate_risk(features):
    score = 0
    indicators = []
    breakdown = []

    checks = [
        (
            features["uses_ip_address"],
            30,
            "Uses an IP address instead of a domain"
        ),
        (
            not features["uses_https"],
            10,
            "Does not use HTTPS"
        ),
        (
            features["url_length"] > 75,
            15,
            "Unusually long URL"
        ),
        (
            features["subdomain_count"] > 2,
            15,
            "Contains many subdomains"
        ),
        (
            features["has_at_symbol"],
            20,
            "Contains an @ symbol"
        ),
        (
            features["has_suspicious_words"],
            10,
            "Contains suspicious keywords"
        )
    ]

    for triggered, points, description in checks:
        if triggered:
            score += points
            indicators.append(description)

        breakdown.append({
            "indicator": description,
            "points": points,
            "triggered": triggered
        })

    score = min(score, 100)

    if score >= 60:
        level = "High"
    elif score >= 30:
        level = "Medium"
    else:
        level = "Low"

    return {
        "score": score,
        "level": level,
        "indicators": indicators,
        "breakdown": breakdown
    }
