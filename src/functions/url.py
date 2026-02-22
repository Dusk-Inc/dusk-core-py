from urllib.parse import urljoin, urlsplit, urlunsplit


def to_url(base_url: str, path: str) -> str:
    trimmed_path = path.strip()
    if trimmed_path.startswith("http://") or trimmed_path.startswith("https://"):
        return trimmed_path

    base = urlsplit(base_url)
    if not base.scheme or not base.netloc:
        raise ValueError("Invalid base URL")

    if trimmed_path.startswith("/"):
        base_path = base.path[:-1] if base.path.endswith("/") else base.path
        joined = trimmed_path if base_path == "/" else f"{base_path}{trimmed_path}"
        return urlunsplit((base.scheme, base.netloc, joined, "", ""))

    base_path = base.path if base.path.endswith("/") else f"{base.path}/"
    normalized_base = urlunsplit((base.scheme, base.netloc, base_path, base.query, base.fragment))
    return urljoin(normalized_base, trimmed_path)
