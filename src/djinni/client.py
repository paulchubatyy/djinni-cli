from __future__ import annotations

import sys
from typing import Any

import httpx

from djinni.config import DjinniConfig


class DjinniAPIError(Exception):
    def __init__(self, status_code: int, message: str):
        self.status_code = status_code
        self.message = message
        super().__init__(f"[{status_code}] {message}")


def _exit_code_for(status_code: int) -> int:
    if status_code in (401, 403):
        return 3
    if status_code == 404:
        return 4
    if status_code in (400, 422):
        return 5
    return 1


class DjinniClient:
    def __init__(self, config: DjinniConfig):
        if not config.api_key:
            print(
                "Error: No API key provided. Set DJINNI_API_KEY or use --api-key.",
                file=sys.stderr,
            )
            raise SystemExit(3)
        self._base = config.base_url.rstrip("/")
        self._http = httpx.Client(
            headers={
                "X-API-Key": config.api_key,
                "User-Agent": "djinni-cli/0.1.0",
            },
            timeout=httpx.Timeout(connect=30, read=60, write=30, pool=30),
        )

    def _url(self, path: str) -> str:
        return f"{self._base}/{path.lstrip('/')}"

    def _request(self, method: str, path: str, **kwargs: Any) -> Any:
        try:
            resp = self._http.request(method, self._url(path), **kwargs)
        except httpx.ConnectError as e:
            print(f"Error: Connection failed: {e}", file=sys.stderr)
            raise SystemExit(2) from None
        except httpx.TimeoutException as e:
            print(f"Error: Request timed out: {e}", file=sys.stderr)
            raise SystemExit(2) from None

        if resp.status_code == 204:
            return None
        if resp.status_code >= 400:
            try:
                body = resp.json()
                msg = body.get("message", resp.text)
            except Exception:
                msg = resp.text
            raise DjinniAPIError(resp.status_code, msg)

        return resp.json()

    def get(self, path: str, **params: Any) -> Any:
        filtered = {k: v for k, v in params.items() if v is not None}
        return self._request("GET", path, params=filtered)

    def post(self, path: str, json: dict | None = None, **params: Any) -> Any:
        filtered = {k: v for k, v in params.items() if v is not None}
        return self._request("POST", path, json=json, params=filtered)

    def put(self, path: str, json: dict | None = None, **params: Any) -> Any:
        filtered = {k: v for k, v in params.items() if v is not None}
        return self._request("PUT", path, json=json, params=filtered)

    def delete(self, path: str) -> Any:
        return self._request("DELETE", path)

    def paginate_all(self, path: str, **params: Any) -> list[dict]:
        items: list[dict] = []
        offset = 0
        limit = 100
        while True:
            data = self.get(path, offset=offset, limit=limit, **params)
            items.extend(data.get("items", []))
            total = data.get("total", 0)
            if offset + limit >= total:
                break
            offset += limit
        return items
