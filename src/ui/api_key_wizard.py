from PyQt5.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox, QWidget
from PyQt5.QtCore import Qt, QPoint
from PyQt5.QtGui import QFont, QMouseEvent


class APIKeyWizard(QDialog):
    def __init__(self, parent, config, client):
        super().__init__(parent)
        self.config = config
        self.client = client
        self._drag_pos = None
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("设置")
        self.setMinimumWidth(320)
        self.setModal(True)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)

        self.setStyleSheet("""
            QDialog {
                background-color: #f5f5f5;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setSpacing(0)
        layout.setContentsMargins(0, 0, 0, 0)

        header = QWidget()
        header.setFixedHeight(32)
        header.setStyleSheet("background-color: #ffffff; border-bottom: 1px solid #eee;")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(10, 0, 8, 0)

        title = QLabel("设置")
        title.setFont(QFont("Microsoft YaHei", 10, QFont.Bold))
        title.setStyleSheet("color: #1a1a1a;")
        header_layout.addWidget(title)

        header_layout.addStretch()

        close_btn = QPushButton("✕")
        close_btn.setFixedSize(22, 22)
        close_btn.setStyleSheet("""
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
        close_btn.clicked.connect(self.reject)
        header_layout.addWidget(close_btn)

        layout.addWidget(header)

        content = QWidget()
        content.setStyleSheet("background-color: #ffffff;")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(14, 12, 14, 12)
        content_layout.setSpacing(10)

        self.api_key_input = self.add_field(content_layout, "API Key", self.config.get_api_key() or "", True)
        self.interval_input = self.add_field(content_layout, "刷新间隔", str(self.config.get("auto_refresh_interval", 300)), False, "秒")
        self.threshold_input = self.add_field(content_layout, "预警阈值", str(self.config.get("alert_threshold", 10.0)), False, "元")

        content_layout.addStretch()

        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(8)

        self.test_btn = QPushButton("测试")
        self.test_btn.setFixedHeight(28)
        self.test_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: 1px solid #ddd;
                border-radius: 6px;
                font-size: 11px;
                padding: 0 12px;
            }
            QPushButton:hover {
                background-color: #f5f5f5;
            }
        """)
        self.test_btn.clicked.connect(self.test_connection)
        btn_layout.addWidget(self.test_btn)

        btn_layout.addStretch()

        self.save_btn = QPushButton("保存")
        self.save_btn.setFixedHeight(28)
        self.save_btn.setStyleSheet("""
            QPushButton {
                background-color: #1a1a1a;
                color: white;
                border: none;
                border-radius: 6px;
                font-size: 11px;
                padding: 0 16px;
            }
            QPushButton:hover {
                background-color: #333;
            }
        """)
        self.save_btn.clicked.connect(self.save_config)
        btn_layout.addWidget(self.save_btn)

        content_layout.addLayout(btn_layout)

        layout.addWidget(content)

    def add_field(self, parent, label_text, value, is_password, suffix=None):
        row = QHBoxLayout()
        row.setSpacing(8)

        label = QLabel(label_text)
        label.setFixedWidth(56)
        label.setStyleSheet("color: #888; font-size: 11px;")
        row.addWidget(label)

        input_field = QLineEdit()
        input_field.setText(value)
        if is_password:
            input_field.setEchoMode(QLineEdit.Password)
        input_field.setFixedHeight(28)
        input_field.setStyleSheet("""
            QLineEdit {
                border: 1px solid #e8e8e8;
                border-radius: 6px;
                padding: 0 8px;
                font-size: 11px;
                background: #fafafa;
            }
            QLineEdit:focus {
                border-color: #1a1a1a;
                background: #fff;
            }
        """)
        row.addWidget(input_field)

        if suffix:
            suffix_label = QLabel(suffix)
            suffix_label.setStyleSheet("color: #bbb; font-size: 10px;")
            suffix_label.setFixedWidth(20)
            row.addWidget(suffix_label)

        parent.addLayout(row)
        return input_field

    def test_connection(self):
        api_key = self.api_key_input.text().strip()
        if not api_key:
            QMessageBox.warning(self, "错误", "请先输入 API Key")
            return

        test_client = type(self.client)(api_key)
        if test_client.validate_api_key():
            QMessageBox.information(self, "成功", "API Key 有效")
        else:
            QMessageBox.warning(self, "失败", "API Key 无效")

    def save_config(self):
        api_key = self.api_key_input.text().strip()
        if not api_key:
            QMessageBox.warning(self, "错误", "API Key 不能为空")
            return

        try:
            interval = int(self.interval_input.text())
            if interval < 60:
                QMessageBox.warning(self, "错误", "间隔不能小于 60 秒")
                return
        except ValueError:
            QMessageBox.warning(self, "错误", "间隔必须是数字")
            return

        try:
            threshold = float(self.threshold_input.text())
            if threshold < 0:
                QMessageBox.warning(self, "错误", "阈值不能为负")
                return
        except ValueError:
            QMessageBox.warning(self, "错误", "阈值必须是数字")
            return

        self.config.set_api_key(api_key)
        self.config.set("auto_refresh_interval", interval)
        self.config.set("alert_threshold", threshold)

        QMessageBox.information(self, "成功", "已保存")
        self.accept()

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
