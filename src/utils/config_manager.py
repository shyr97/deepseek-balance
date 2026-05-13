import json
import os
from typing import Any, Optional


class ConfigManager:
    def __init__(self, config_path: str):
        self.config_path = config_path
        os.makedirs(os.path.dirname(config_path), exist_ok=True)
        self.config = self.load_config()

    def load_config(self) -> dict:
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                pass
        return self.get_default_config()

    def save_config(self):
        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)

    def get(self, key: str, default: Any = None) -> Any:
        return self.config.get(key, default)

    def set(self, key: str, value: Any):
        self.config[key] = value
        self.save_config()

    def get_api_key(self) -> Optional[str]:
        return self.config.get("api_key")

    def set_api_key(self, api_key: str):
        self.config["api_key"] = api_key
        self.save_config()

    @staticmethod
    def get_default_config() -> dict:
        return {
            "api_key": "",
            "auto_refresh_enabled": True,
            "auto_refresh_interval": 60,
            "alert_threshold": 10.0
        }
