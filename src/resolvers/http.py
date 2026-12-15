import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def make_session() -> requests.Session:
    s = requests.Session()
    s.headers["User-Agent"] = "price-tracker/0.1 (personal project)"
    s.headers["Accept"] = "application/json"

    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allow_methods=["HEAD", "GET", "OPTIONS"],
        respect_retry_after_header=True
    )

    adapter = HTTPAdapter(max_retries=retry_strategy)
    s.mount("https://", adapter)
    return s

def get_json(session: requests.Session, url: str, timeout: float = 10) -> dict:
    resp = session.get(url, timeout=timeout)
    resp.raise_for_status()
    return resp.json()