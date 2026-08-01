import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Settings:
    bot_token: str
    manager_id: int
    channel_link: str
    consultation_url: str
    quiz_path: Path = BASE_DIR / "data" / "thinking_types_quiz.json"

    @classmethod
    def from_env(cls) -> "Settings":
        bot_token = os.getenv("BOT_TOKEN", "").strip()
        if not bot_token:
            raise ValueError("BOT_TOKEN is not set in .env file")

        manager_id_raw = os.getenv("MANAGER_ID", "").strip()
        if not manager_id_raw:
            raise ValueError("MANAGER_ID is not set in .env file")

        return cls(
            bot_token=bot_token,
            manager_id=int(manager_id_raw),
            channel_link=os.getenv("CHANNEL_LINK", "").strip(),
            consultation_url=os.getenv("CONSULTATION_URL", "").strip(),
        )


settings = Settings.from_env()
