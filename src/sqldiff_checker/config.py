from dataclasses import dataclass
import os

@dataclass(frozen=True)
class Settings:
    app_name: str = "SqlDiff_Checker"
    env: str = os.getenv("APP_ENV", "production")
    batch_size: int = 100
    timeout_sec: float = 12.5
