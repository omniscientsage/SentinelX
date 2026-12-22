
from urllib.parse import urlsplit
import ipaddress


def validate_url(url):
    url = url.strip()

    if not url:
        raise ValueError("URL cannot be empty.")

    if any(char.isspace() or ord(char) < 32 for char in url):
        raise ValueError("URL cannot contain whitespace or control characters.")

    if "\\" in url:
        raise ValueError("URL cannot contain backslashes.")

    if "://" not in url:
        url = "https://" + url

    try:
        parsed = urlsplit(url)
        hostname = parsed.hostname

        if parsed.scheme.lower() not in ["http", "https"]:
            raise ValueError("Only HTTP and HTTPS URLs are allowed.")

        if not hostname:
            raise ValueError("Invalid URL: hostname is missing.")

        if parsed.username or parsed.password:
            raise ValueError("URLs containing credentials are not allowed.")

        parsed.port

        try:
            ipaddress.ip_address(hostname)
        except ValueError:
            try:
                ascii_hostname = hostname.encode("idna").decode("ascii")
            except UnicodeError:
                raise ValueError("Invalid domain name.")

            domain = ascii_hostname.rstrip(".")

            if not domain or len(domain) > 253:
                raise ValueError("Invalid domain name.")

            labels = domain.split(".")

            for label in labels:
                if (
                    not label
                    or len(label) > 63
                    or label.startswith("-")
                    or label.endswith("-")
                    or not all(
                        char.isalnum() or char == "-"
                        for char in label
                    )
                ):
                    raise ValueError("Invalid domain name.")

    except ValueError as error:
        raise ValueError(str(error))

    return url


def extract_url_features(url):
    url = validate_url(url)
    parsed = urlsplit(url)
    hostname = parsed.hostname

    try:
        ipaddress.ip_address(hostname)
        uses_ip_address = True
    except ValueError:
        uses_ip_address = False

    return {
        "url_length": len(url),
        "uses_https": parsed.scheme.lower() == "https",
        "hostname": hostname,
        "uses_ip_address": uses_ip_address,
        "subdomain_count": max(0, len(hostname.split(".")) - 2),
        "has_at_symbol": "@" in url,
        "has_suspicious_words": any(
            word in url.lower()
            for word in ["login", "verify", "account", "update", "secure"]
        )
    }
