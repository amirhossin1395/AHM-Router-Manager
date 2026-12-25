"""Contract implemented by each router integration."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AdapterInfo:
    key: str
    name: str
    description: str
    status: str
    capabilities: tuple[str, ...] = ()


class RouterAdapter:
    key = "base"

    def info(self) -> AdapterInfo:
        raise NotImplementedError
