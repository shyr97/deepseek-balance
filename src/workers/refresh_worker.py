from PyQt5.QtCore import QThread, pyqtSignal
import logging
from datetime import datetime
import time

logger = logging.getLogger(__name__)


class BalanceRefreshWorker(QThread):
    balance_updated = pyqtSignal(dict)
    error_occurred = pyqtSignal(str)
    status_changed = pyqtSignal(str)

    def __init__(self, client, db):
        super().__init__()
        self.client = client
        self.db = db
        self.running = True
        self.interval = 300

    def run(self):
        while self.running:
            try:
                self.status_changed.emit("正在查询余额...")
                balance_data = self.client.get_balance()
                self.db.save_balance(balance_data)
                self.balance_updated.emit(balance_data)
                self.status_changed.emit(f"查询成功 - 余额: ¥{balance_data['total_balance']:.2f}")
            except Exception as e:
                logger.error(f"余额查询失败: {e}")
                self.error_occurred.emit(str(e))
                self.status_changed.emit(f"查询失败: {e}")

            for _ in range(self.interval):
                if not self.running:
                    break
                time.sleep(1)

    def stop(self):
        self.running = False

    def set_interval(self, seconds: int):
        self.interval = seconds
