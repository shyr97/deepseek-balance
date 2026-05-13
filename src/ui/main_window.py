from PyQt5.QtWidgets import QMainWindow, QVBoxLayout, QHBoxLayout, QWidget, QTableWidget, QTableWidgetItem, QHeaderView, QPushButton, QMessageBox, QLabel, QFrame, QGroupBox, QStatusBar, QGraphicsDropShadowEffect, QMenu
from PyQt5.QtCore import Qt, QTimer, QRectF, QPoint
from PyQt5.QtGui import QFont, QColor, QIcon, QPainter, QPainterPath, QLinearGradient, QPen, QBrush, QMouseEvent
from datetime import datetime
import logging

from src.ui.widgets.balance_card import BalanceCard
from src.ui.widgets.status_bar import StatusBarWidget
from src.ui.api_key_wizard import APIKeyWizard
from src.workers.refresh_worker import BalanceRefreshWorker

logger = logging.getLogger(__name__)


class MainWindow(QMainWindow):
    def __init__(self, config, db, client):
        super().__init__()
        self.config = config
        self.db = db
        self.client = client
        self.refresh_worker = None
        self._drag_pos = None

        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground, False)

        self.setWindowTitle("DeepSeek 余额")
        self.setMinimumSize(300, 220)
        self.setMaximumSize(300, 260)
        self.setup_ui()
        self.load_history()

    def setup_ui(self):
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
        """)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)

        header = QWidget()
        header.setFixedHeight(32)
        header.setStyleSheet("background-color: #ffffff; border-bottom: 1px solid #eee;")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(8, 0, 4, 0)
        header_layout.setSpacing(2)

        title = QLabel("DeepSeek")
        title.setFont(QFont("Microsoft YaHei", 10, QFont.Bold))
        title.setStyleSheet("color: #1a1a1a;")
        header_layout.addWidget(title)

        header_layout.addStretch()

        self.btn_pin = QPushButton()
        self.btn_pin.setFixedSize(22, 22)
        self.btn_pin.setToolTip("置顶")
        self.btn_pin.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                border-radius: 11px;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #f0f0f0;
            }
        """)
        self.btn_pin.setText("📌")
        self.btn_pin.clicked.connect(self.toggle_pin)
        header_layout.addWidget(self.btn_pin)

        self.btn_settings = QPushButton()
        self.btn_settings.setFixedSize(22, 22)
        self.btn_settings.setToolTip("设置")
        self.btn_settings.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                border-radius: 11px;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #f0f0f0;
            }
        """)
        self.btn_settings.setText("⚙")
        self.btn_settings.clicked.connect(self.show_settings)
        header_layout.addWidget(self.btn_settings)

        self.btn_refresh = QPushButton()
        self.btn_refresh.setFixedSize(22, 22)
        self.btn_refresh.setToolTip("刷新")
        self.btn_refresh.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                border-radius: 11px;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #f0f0f0;
            }
        """)
        self.btn_refresh.setText("↻")
        self.btn_refresh.clicked.connect(self.manual_refresh)
        header_layout.addWidget(self.btn_refresh)

        self.btn_close = QPushButton()
        self.btn_close.setFixedSize(22, 22)
        self.btn_close.setToolTip("退出")
        self.btn_close.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                border-radius: 11px;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #fee;
                color: #e74c3c;
            }
        """)
        self.btn_close.setText("✕")
        self.btn_close.clicked.connect(self.close)
        header_layout.addWidget(self.btn_close)

        main_layout.addWidget(header)

        self.balance_card = BalanceCard()
        main_layout.addWidget(self.balance_card)

        history_section = QWidget()
        history_section.setStyleSheet("background-color: #ffffff;")
        history_layout = QVBoxLayout(history_section)
        history_layout.setContentsMargins(8, 4, 8, 4)
        history_layout.setSpacing(2)

        self.history_table = QTableWidget()
        self.history_table.setColumnCount(3)
        self.history_table.setHorizontalHeaderLabels(["时间", "变化", "类型"])
        self.history_table.horizontalHeader().setVisible(False)
        self.history_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.history_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.history_table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.history_table.verticalHeader().setVisible(False)
        self.history_table.verticalHeader().setDefaultSectionSize(20)
        self.history_table.setShowGrid(False)
        self.history_table.setSelectionMode(QTableWidget.NoSelection)
        self.history_table.setFocusPolicy(Qt.NoFocus)
        self.history_table.setStyleSheet("""
            QTableWidget {
                background: transparent;
                border: none;
                font-size: 10px;
            }
            QTableWidget::item {
                padding: 1px 4px;
                border-bottom: 1px solid #f8f8f8;
            }
            QTableWidget::item:selected {
                background: transparent;
            }
        """)
        history_layout.addWidget(self.history_table)

        main_layout.addWidget(history_section)

        status_bar = QStatusBar()
        status_bar.setFixedHeight(24)
        status_bar.setStyleSheet("QStatusBar { background: #fafafa; border-top: 1px solid #eee; }")
        self.status_bar_widget = StatusBarWidget()
        status_bar.addWidget(self.status_bar_widget)
        self.setStatusBar(status_bar)

    def toggle_pin(self):
        flags = self.windowFlags()
        if flags & Qt.WindowStaysOnTopHint:
            self.setWindowFlags(flags & ~Qt.WindowStaysOnTopHint)
            self.btn_pin.setStyleSheet("""
                QPushButton {
                    background: transparent;
                    border: none;
                    border-radius: 14px;
                    font-size: 14px;
                }
                QPushButton:hover {
                    background-color: #f0f0f0;
                }
            """)
        else:
            self.setWindowFlags(flags | Qt.WindowStaysOnTopHint)
            self.btn_pin.setStyleSheet("""
                QPushButton {
                    background: #f0f0f0;
                    border: none;
                    border-radius: 14px;
                    font-size: 14px;
                }
                QPushButton:hover {
                    background-color: #e0e0e0;
                }
            """)
        self.show()

    def mousePressEvent(self, event: QMouseEvent):
        if event.button() == Qt.LeftButton:
            self._drag_pos = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event: QMouseEvent):
        if self._drag_pos is not None and event.buttons() == Qt.LeftButton:
            self.move(event.globalPos() - self._drag_pos)
            event.accept()

    def mouseReleaseEvent(self, event: QMouseEvent):
        self._drag_pos = None

    def manual_refresh(self):
        self.btn_refresh.setEnabled(False)
        self.status_bar_widget.set_status("查询中...", "info")

        try:
            balance_data = self.client.get_balance()
            self.db.save_balance(balance_data)
            self.balance_card.update_balance(balance_data)
            self.load_history()
            self.status_bar_widget.set_status(f"已更新", "success")
        except Exception as e:
            logger.error(f"手动查询失败: {e}")
            self.status_bar_widget.set_status(f"失败", "error")
        finally:
            self.btn_refresh.setEnabled(True)

    def load_history(self):
        self.history_table.setRowCount(0)
        changes = self.db.get_balance_changes()

        if not changes:
            self.history_table.setRowCount(1)
            self.history_table.setSpan(0, 0, 1, 3)
            item = QTableWidgetItem("暂无变化")
            item.setTextAlignment(Qt.AlignCenter)
            item.setForeground(QColor("#ccc"))
            item.setFont(QFont("Microsoft YaHei", 9))
            self.history_table.setItem(0, 0, item)
            return

        for i, change in enumerate(changes[:10]):
            self.history_table.insertRow(i)

            time_str = change["timestamp"].strftime("%H:%M")
            time_item = QTableWidgetItem(time_str)
            time_item.setForeground(QColor("#bbb"))
            time_item.setFont(QFont("Microsoft YaHei", 9))
            self.history_table.setItem(i, 0, time_item)

            change_amount = change["change_amount"]
            if change["change_type"] == "decrease":
                change_text = f"-¥{abs(change_amount):.2f}"
                change_color = QColor("#e74c3c")
            else:
                change_text = f"+¥{change_amount:.2f}"
                change_color = QColor("#27ae60")

            change_item = QTableWidgetItem(change_text)
            change_item.setForeground(change_color)
            change_item.setFont(QFont("Microsoft YaHei", 9, QFont.Bold))
            change_item.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            self.history_table.setItem(i, 1, change_item)

            status_item = QTableWidgetItem("消耗" if change["change_type"] == "decrease" else "充值")
            status_item.setForeground(QColor("#ccc"))
            status_item.setFont(QFont("Microsoft YaHei", 8))
            status_item.setTextAlignment(Qt.AlignCenter)
            self.history_table.setItem(i, 2, status_item)

        self.history_table.resizeRowsToContents()

    def start_auto_refresh(self):
        if self.refresh_worker:
            self.refresh_worker.stop()
            self.refresh_worker.wait()

        interval = self.config.get("auto_refresh_interval", 300)
        self.refresh_worker = BalanceRefreshWorker(self.client, self.db)
        self.refresh_worker.set_interval(interval)
        self.refresh_worker.balance_updated.connect(self.on_balance_updated)
        self.refresh_worker.error_occurred.connect(self.on_error_occurred)
        self.refresh_worker.status_changed.connect(self.on_status_changed)
        self.refresh_worker.start()

    def on_balance_updated(self, balance_data):
        self.balance_card.update_balance(balance_data)
        self.load_history()

    def on_error_occurred(self, error_msg):
        self.status_bar_widget.set_status(f"错误", "error")

    def on_status_changed(self, status_msg):
        self.status_bar_widget.set_status(status_msg, "info")

    def show_settings(self):
        wizard = APIKeyWizard(self, self.config, self.client)
        if wizard.exec_():
            pass

    def closeEvent(self, event):
        if self.refresh_worker:
            self.refresh_worker.stop()
            self.refresh_worker.wait()
        event.accept()
