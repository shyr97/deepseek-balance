import sys
import os
import logging
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt

from src.utils.config_manager import ConfigManager
from src.db.database import DatabaseManager
from src.api.deepseek_client import DeepSeekClient
from src.ui.main_window import MainWindow
from src.ui.api_key_wizard import APIKeyWizard

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("tokens_monitor.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def main():
    app = QApplication(sys.argv)
    app.setAttribute(Qt.AA_EnableHighDpiScaling)
    app.setAttribute(Qt.AA_UseHighDpiPixmaps)
    app.setStyle("Fusion")

    app.setStyleSheet("""
        QMainWindow {
            background-color: #f5f5f5;
        }
        QWidget {
            font-family: "Microsoft YaHei";
        }
    """)

    config_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config", "config.json")
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "tokens_monitor.db")

    config = ConfigManager(config_path)
    db = DatabaseManager(db_path)

    api_key = config.get_api_key()
    if not api_key:
        client = DeepSeekClient("")
        wizard = APIKeyWizard(None, config, client)
        if wizard.exec_():
            api_key = config.get_api_key()
        else:
            sys.exit(0)

    client = DeepSeekClient(api_key)
    window = MainWindow(config, db, client)
    window.show()

    if config.get("auto_refresh_enabled", True):
        window.start_auto_refresh()
    else:
        window.manual_refresh()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
