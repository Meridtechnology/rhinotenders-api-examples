"""Minimal Python 3 client for the RhinoTenders Read-Only Data API (zero external dependencies)."""

from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from typing import Any


class RhinoTendersClient:
    def __init__(
        self,
        token: str,
        base_url: str = "https://api.rhinotenders.com/api/v1/sandbox",
        timeout: int = 15,
    ) -> None:
        self.token = token
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _get(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        query = f"?{urllib.parse.urlencode(params)}" if params else ""
        url = f"{self.base_url}{path}{query}"
        req = urllib.request.Request(
            url,
            headers={
                "Authorization": f"Bearer {self.token}",
                "Accept": "application/json",
            },
            method="GET",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def status(self) -> dict[str, Any]:
        return self._get("/status")

    def filters(self) -> dict[str, Any]:
        return self._get("/tenders/filters")

    def organizations(self, search: str | None = None, per_page: int = 20) -> dict[str, Any]:
        params: dict[str, Any] = {"per_page": per_page}
        if search:
            params["search"] = search
        return self._get("/organizations", params)

    def list_tenders(self, **params: Any) -> dict[str, Any]:
        return self._get("/tenders", params)

    def get_tender(self, tender_id: int) -> dict[str, Any]:
        return self._get(f"/tenders/{tender_id}")


if __name__ == "__main__":
    token = os.environ.get("RHINO_API_TOKEN")
    if not token:
        raise SystemExit("Set RHINO_API_TOKEN in your environment first.")

    base_url = os.environ.get(
        "RHINO_API_BASE_URL", "https://api.rhinotenders.com/api/v1/sandbox"
    )
    client = RhinoTendersClient(token=token, base_url=base_url)

    print("Status:", json.dumps(client.status(), indent=2, ensure_ascii=False))
    tenders = client.list_tenders(tender_type="International", per_page=5)
    print("Tenders:", json.dumps(tenders, indent=2, ensure_ascii=False)[:1000])
