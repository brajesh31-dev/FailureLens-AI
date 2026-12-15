"""Deterministic file cache for recording and replaying external API calls."""

from __future__ import annotations

import hashlib
import json
import re
import tempfile
from collections.abc import Awaitable, Callable
from pathlib import Path
from typing import Any

from .base import ProviderUnavailable


class RequestCache:
    """Caches JSON-compatible results by a stable hash of a sanitized request payload."""

    def __init__(self, root: Path, mode: str = "live") -> None:
        self.root = root
        self.mode = mode.lower()

    @staticmethod
    def key(namespace: str, payload: dict[str, Any]) -> str:
        normalized = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        digest = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
        return f"{namespace}-{digest}"

    def _path(self, namespace: str, payload: dict[str, Any]) -> Path:
        if re.fullmatch(r"[a-z][a-z0-9-]{0,63}", namespace) is None:
            raise ValueError("Invalid provider cache namespace")
        folder = self.root / namespace
        if not folder.resolve().is_relative_to(self.root.resolve()):
            raise ValueError("Provider cache folder is outside the configured root")
        return folder / f"{self.key(namespace, payload)}.json"

    async def get_or_fetch(
        self,
        namespace: str,
        payload: dict[str, Any],
        fetch: Callable[[], Awaitable[dict[str, Any]]],
    ) -> dict[str, Any]:
        path = self._path(namespace, payload)
        if self.mode == "replay":
            try:
                value = json.loads(path.read_text(encoding="utf-8"))
            except FileNotFoundError:
                raise ProviderUnavailable(
                    f"No replay fixture for {namespace}. Use a saved demo case or run in live mode."
                ) from None
            except (UnicodeError, json.JSONDecodeError):
                raise ProviderUnavailable(f"Invalid replay fixture for {namespace}.") from None
            if not isinstance(value, dict):
                raise ProviderUnavailable(f"Invalid replay fixture for {namespace}.")
            return value

        result = await fetch()
        if self.mode == "record":
            serialized = json.dumps(result, indent=2, ensure_ascii=False)
            path.parent.mkdir(parents=True, exist_ok=True)
            temp_path = None
            try:
                with tempfile.NamedTemporaryFile(
                    mode="w", encoding="utf-8", prefix=".record-", dir=path.parent, delete=False
                ) as pending:
                    temp_path = Path(pending.name)
                    pending.write(serialized)
                temp_path.replace(path)
            finally:
                if temp_path is not None:
                    temp_path.unlink(missing_ok=True)
        return result
