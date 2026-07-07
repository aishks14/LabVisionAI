"""
=========================================================
LabVisionAI
Application Cache

Author  : Aishwarya Kumar Singh
Version : 1.0.0

In-memory application cache.

=========================================================
"""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any


class Cache:
    """Simple in-memory cache with expiration."""

    def __init__(self):
        self._cache: dict[str, dict[str, Any]] = {}

    def set(
        self,
        key: str,
        value: Any,
        ttl: int | None = None,
    ) -> None:
        expires_at = None

        if ttl is not None:
            expires_at = datetime.now() + timedelta(seconds=ttl)

        self._cache[key] = {
            "value": value,
            "expires_at": expires_at,
        }

    def get(
        self,
        key: str,
        default: Any = None,
    ) -> Any:
        item = self._cache.get(key)

        if item is None:
            return default

        expires_at = item["expires_at"]

        if (
            expires_at is not None
            and datetime.now() > expires_at
        ):
            self.delete(key)
            return default

        return item["value"]

    def exists(self, key: str) -> bool:
        return self.get(key) is not None

    def delete(self, key: str) -> bool:
        if key not in self._cache:
            return False

        del self._cache[key]
        return True

    def clear(self) -> None:
        self._cache.clear()

    def cleanup(self) -> None:
        expired_keys = []

        now = datetime.now()

        for key, item in self._cache.items():
            expires_at = item["expires_at"]

            if (
                expires_at is not None
                and now > expires_at
            ):
                expired_keys.append(key)

        for key in expired_keys:
            del self._cache[key]

    def keys(self) -> list[str]:
        self.cleanup()
        return list(self._cache.keys())

    def values(self) -> list[Any]:
        self.cleanup()
        return [
            item["value"]
            for item in self._cache.values()
        ]

    def items(self) -> dict[str, Any]:
        self.cleanup()

        return {
            key: value["value"]
            for key, value in self._cache.items()
        }

    def size(self) -> int:
        self.cleanup()
        return len(self._cache)


cache = Cache()