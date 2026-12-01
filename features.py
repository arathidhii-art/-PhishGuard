"""URL feature extraction for PhishGuard."""
import re
from urllib.parse import urlparse

SUSPICIOUS_WORDS = ["login", "verify", "update", "secure", "account", "bank",
                    "paypal", "confirm", "signin", "password", "wallet", "free"]
SUSPICIOUS_TLDS = (".tk", ".xyz", ".top", ".ml", ".ga", ".cf", ".gq", ".click", ".work")
IP_PATTERN = re.compile(r"^\d{1,3}(\.\d{1,3}){3}$")

FEATURE_NAMES = ["url_length", "host_length", "path_length", "num_dots", "num_hyphens",
                 "num_digits", "num_special", "has_at", "has_ip", "is_https",
                 "subdomain_count", "suspicious_words", "suspicious_tld", "double_slash_in_path"]


def extract_features(url: str) -> list:
    if "://" not in url:
        url = "http://" + url
    parsed = urlparse(url)
    host = parsed.netloc.split(":")[0].lower()
    path = parsed.path + ("?" + parsed.query if parsed.query else "")
    lowered = url.lower()
    parts = host.split(".")
    return [
        len(url),
        len(host),
        len(path),
        url.count("."),
        url.count("-"),
        sum(c.isdigit() for c in url),
        sum(url.count(c) for c in "@?=%&_"),
        int("@" in url),
        int(bool(IP_PATTERN.match(host))),
        int(parsed.scheme == "https"),
        max(len(parts) - 2, 0),
        sum(w in lowered for w in SUSPICIOUS_WORDS),
        int(host.endswith(SUSPICIOUS_TLDS)),
        int("//" in parsed.path),
    ]
