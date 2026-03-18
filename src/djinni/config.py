from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass
class DjinniConfig:
    api_key: str = ""
    base_url: str = "https://djinni.co/api/v2"

    @classmethod
    def load(cls, api_key: str | None = None, base_url: str | None = None) -> DjinniConfig:
        load_dotenv()
        return cls(
            api_key=api_key if api_key else os.environ.get("DJINNI_API_KEY", ""),
            base_url=base_url if base_url else os.environ.get("DJINNI_BASE_URL", cls.base_url),
        )
