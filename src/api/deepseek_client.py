import requests
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class DeepSeekClient:
    BASE_URL = "https://api.deepseek.com"

    def __init__(self, api_key: str):
        self.api_key = api_key
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        })

    def get_balance(self) -> dict:
        try:
            response = self.session.get(f"{self.BASE_URL}/user/balance", timeout=30)
            response.raise_for_status()
            data = response.json()

            balance_infos = data.get("balance_infos", [])
            if balance_infos:
                info = balance_infos[0]
                total_balance = float(info.get("total_balance", 0))
                granted_balance = float(info.get("granted_balance", 0))
                topped_up_balance = float(info.get("topped_up_balance", 0))
                currency = info.get("currency", "CNY")
            else:
                total_balance = 0.0
                granted_balance = 0.0
                topped_up_balance = 0.0
                currency = "CNY"

            return {
                "total_balance": total_balance,
                "granted_balance": granted_balance,
                "topped_up_balance": topped_up_balance,
                "currency": currency,
                "is_available": data.get("is_available", False),
                "timestamp": datetime.now()
            }
        except requests.exceptions.Timeout:
            raise Exception("请求超时，请检查网络连接")
        except requests.exceptions.ConnectionError:
            raise Exception("无法连接到 DeepSeek API")
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 401:
                raise Exception("API Key 无效，请检查配置")
            elif e.response.status_code == 429:
                raise Exception("请求过于频繁，请稍后重试")
            else:
                raise Exception(f"API 错误: {e.response.status_code}")
        except Exception as e:
            raise Exception(f"未知错误: {str(e)}")

    def validate_api_key(self) -> bool:
        try:
            response = self.session.get(f"{self.BASE_URL}/user/balance", timeout=10)
            return response.status_code == 200
        except Exception:
            return False
