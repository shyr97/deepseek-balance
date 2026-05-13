from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel
from PyQt5.QtCore import Qt, QRectF
from PyQt5.QtGui import QFont, QColor, QLinearGradient, QPainter, QBrush, QFontMetrics
from datetime import datetime


class GradientLabel(QLabel):
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.gradient_colors = [
            QColor("#FF6B6B"),
            QColor("#FFA07A"),
            QColor("#FFD700"),
            QColor("#98FB98"),
            QColor("#87CEEB"),
            QColor("#BA55D3"),
            QColor("#FF6B6B"),
        ]

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        metrics = QFontMetrics(self.font())
        text_width = metrics.horizontalAdvance(self.text())

        rect = self.rect()
        gradient = QLinearGradient(0, 0, text_width, 0)

        for i, color in enumerate(self.gradient_colors):
            gradient.setColorAt(i / (len(self.gradient_colors) - 1), color)

        pen = painter.pen()
        pen.setBrush(QBrush(gradient))
        painter.setPen(pen)
        painter.setFont(self.font())
        painter.drawText(rect, int(self.alignment()), self.text())


class BalanceCard(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #ffffff;
            }
        """)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(14, 8, 14, 8)
        main_layout.setSpacing(4)

        top_row = QHBoxLayout()
        top_row.setSpacing(4)

        self.status_dot = QLabel()
        self.status_dot.setFixedSize(5, 5)
        self.status_dot.setStyleSheet("""
            QLabel {
                background-color: #27ae60;
                border-radius: 2px;
            }
        """)
        top_row.addWidget(self.status_dot)

        label = QLabel("余额")
        label.setFont(QFont("Microsoft YaHei", 9))
        label.setStyleSheet("color: #aaa; background: transparent;")
        top_row.addWidget(label)

        top_row.addStretch()

        self.time_label = QLabel("")
        self.time_label.setFont(QFont("Microsoft YaHei", 8))
        self.time_label.setStyleSheet("color: #ccc; background: transparent;")
        top_row.addWidget(self.time_label)

        main_layout.addLayout(top_row)

        self.balance_label = GradientLabel("¥0.00")
        self.balance_label.setFont(QFont("Microsoft YaHei", 22, QFont.Bold))
        self.balance_label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        main_layout.addWidget(self.balance_label)

    def update_balance(self, balance_data: dict):
        self.balance_label.setText(f"¥{balance_data['total_balance']:.2f}")
        self.balance_label.update()

        timestamp = balance_data["timestamp"]
        if isinstance(timestamp, datetime):
            time_str = timestamp.strftime("%H:%M")
        else:
            time_str = str(timestamp)
        self.time_label.setText(time_str)

        if balance_data.get("is_available", False):
            self.status_dot.setStyleSheet("""
                QLabel {
                    background-color: #27ae60;
                    border-radius: 2px;
                }
            """)
        else:
            self.status_dot.setStyleSheet("""
                QLabel {
                    background-color: #e74c3c;
                    border-radius: 2px;
                }
            """)
