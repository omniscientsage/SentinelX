from urllib.parse import urlparse
import ipaddress


def validate_url(url):
    url = url.strip()

    if not url:
        raise ValueError("URL cannot be empty.")

    if any(char.isspace() for char in url):
        raise ValueError("URL cannot contain spaces.")

    if "://" not in url:
        url = "https://" + url

    try:
        parsed = urlparse(url)
        hostname = parsed.hostname

        if parsed.scheme not in ["http", "https"]:
            raise ValueError("Only HTTP and HTTPS URLs are allowed.")

        if not hostname:
            raise ValueError("Invalid URL: hostname is missing.")

        if parsed.username or parsed.password:
            raise ValueError("URLs containing credentials are not allowed.")

        parsed.port  # Checks whether the port is valid.

    except ValueError as error:
        raise ValueError(str(error))

    return url


def extract_url_features(url):
    url = validate_url(url)
    parsed = urlparse(url)
    hostname = parsed.hostname

    try:
        ipaddress.ip_address(hostname)
        uses_ip_address = True
    except ValueError:
        uses_ip_address = False

    features = {
        "url_length": len(url),
        "uses_https": parsed.scheme == "https",
        "hostname": hostname,
        "uses_ip_address": uses_ip_address,
        "subdomain_count": max(0, len(hostname.split(".")) - 2),
        "has_at_symbol": "@" in url,
        "has_suspicious_words": any(
            word in url.lower()
            for word in ["login", "verify", "account", "update", "secure"]
        )
    }

    return features