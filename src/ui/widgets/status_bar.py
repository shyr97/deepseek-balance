from PyQt5.QtWidgets import QFrame, QHBoxLayout, QLabel
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class StatusBarWidget(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 2, 8, 2)
        layout.setSpacing(6)

        self.status_icon = QLabel("●")
        self.status_icon.setStyleSheet("color: #ccc; font-size: 8px;")
        layout.addWidget(self.status_icon)

        self.status_label = QLabel("就绪")
        self.status_label.setFont(QFont("Microsoft YaHei", 9))
        self.status_label.setStyleSheet("color: #aaa;")
        layout.addWidget(self.status_label)

        layout.addStretch()

    def set_status(self, text: str, status_type: str = "info"):
        self.status_label.setText(text)
        if status_type == "success":
            self.status_icon.setStyleSheet("color: #27ae60; font-size: 8px;")
            self.status_label.setStyleSheet("color: #666;")
        elif status_type == "error":
            self.status_icon.setStyleSheet("color: #e74c3c; font-size: 8px;")
            self.status_label.setStyleSheet("color: #e74c3c;")
        elif status_type == "warning":
            self.status_icon.setStyleSheet("color: #f39c12; font-size: 8px;")
            self.status_label.setStyleSheet("color: #f39c12;")
        else:
            self.status_icon.setStyleSheet("color: #ccc; font-size: 8px;")
            self.status_label.setStyleSheet("color: #aaa;")
