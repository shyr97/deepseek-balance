COLORS = {
    "primary": "#2563EB",
    "success": "#10B981",
    "warning": "#F59E0B",
    "danger": "#EF4444",
    "background": "#F8FAFC",
    "card": "#FFFFFF",
    "text_primary": "#1E293B",
    "text_secondary": "#64748B",
    "border": "#E2E8F0"
}

MAIN_WINDOW_STYLE = f"""
QMainWindow {{
    background-color: {COLORS["background"]};
}}
"""

TITLE_BAR_STYLE = f"""
QFrame#titleBar {{
    background-color: {COLORS["primary"]};
    border: none;
}}

QLabel#titleLabel {{
    color: #FFFFFF;
    font-size: 18px;
    font-weight: bold;
}}

QPushButton#headerBtn {{
    background-color: transparent;
    border: none;
    color: #FFFFFF;
    font-size: 16px;
    padding: 8px 12px;
    border-radius: 4px;
}}

QPushButton#headerBtn:hover {{
    background-color: rgba(255, 255, 255, 0.1);
}}
"""

BALANCE_CARD_STYLE = f"""
QFrame#balanceCard {{
    background-color: {COLORS["card"]};
    border: 1px solid {COLORS["border"]};
    border-radius: 8px;
    padding: 20px;
}}

QLabel#balanceLabel {{
    color: {COLORS["primary"]};
    font-size: 32px;
    font-weight: bold;
}}

QLabel#balanceLabel.alert {{
    color: {COLORS["danger"]};
}}

QLabel#cardLabel {{
    color: {COLORS["text_secondary"]};
    font-size: 12px;
}}

QLabel#cardValue {{
    color: {COLORS["text_primary"]};
    font-size: 20px;
    font-weight: bold;
}}
"""

MODEL_FILTER_STYLE = f"""
QFrame#modelFilter {{
    background-color: {COLORS["background"]};
    border: none;
    padding: 8px;
}}

QCheckBox {{
    spacing: 6px;
    padding: 4px 8px;
}}

QCheckBox::indicator {{
    width: 16px;
    height: 16px;
    border-radius: 3px;
    border: 1px solid {COLORS["border"]};
    background-color: {COLORS["card"]};
}}

QCheckBox::indicator:checked {{
    background-color: {COLORS["primary"]};
    border-color: {COLORS["primary"]};
}}

QPushButton#filterBtn {{
    background-color: {COLORS["card"]};
    border: 1px solid {COLORS["border"]};
    border-radius: 4px;
    padding: 4px 12px;
    color: {COLORS["text_secondary"]};
}}

QPushButton#filterBtn:hover {{
    background-color: {COLORS["primary"]};
    color: #FFFFFF;
}}
"""

TIME_SELECTOR_STYLE = f"""
QFrame#timeSelector {{
    background-color: {COLORS["background"]};
    border: none;
    padding: 8px;
}}

QPushButton#granularityBtn {{
    background-color: {COLORS["card"]};
    border: 1px solid {COLORS["border"]};
    border-radius: 4px;
    padding: 6px 16px;
    color: {COLORS["text_secondary"]};
}}

QPushButton#granularityBtn:checked {{
    background-color: {COLORS["primary"]};
    color: #FFFFFF;
    border-color: {COLORS["primary"]};
}}

QComboBox {{
    background-color: {COLORS["card"]};
    border: 1px solid {COLORS["border"]};
    border-radius: 4px;
    padding: 6px 12px;
    min-height: 32px;
}}

QDateEdit {{
    background-color: {COLORS["card"]};
    border: 1px solid {COLORS["border"]};
    border-radius: 4px;
    padding: 6px 12px;
    min-height: 32px;
}}

QPushButton#queryBtn {{
    background-color: {COLORS["primary"]};
    color: #FFFFFF;
    border: none;
    border-radius: 4px;
    padding: 6px 20px;
    min-height: 32px;
}}

QPushButton#queryBtn:hover {{
    background-color: #1D4ED8;
}}
"""

CHART_STYLE = f"""
QFrame#chartFrame {{
    background-color: {COLORS["card"]};
    border: 1px solid {COLORS["border"]};
    border-radius: 8px;
    padding: 12px;
}}

QLabel#chartTitle {{
    color: {COLORS["text_primary"]};
    font-size: 14px;
    font-weight: bold;
}}
"""

STATUS_BAR_STYLE = f"""
QFrame#statusBar {{
    background-color: {COLORS["background"]};
    border-top: 1px solid {COLORS["border"]};
    padding: 8px 16px;
}}

QLabel {{
    color: {COLORS["text_primary"]};
    font-size: 13px;
}}

QComboBox {{
    background-color: {COLORS["card"]};
    border: 1px solid {COLORS["border"]};
    border-radius: 4px;
    padding: 4px 8px;
}}

QDoubleSpinBox {{
    background-color: {COLORS["card"]};
    border: 1px solid {COLORS["border"]};
    border-radius: 4px;
    padding: 4px 8px;
}}
"""

SETTINGS_DIALOG_STYLE = f"""
QDialog {{
    background-color: {COLORS["card"]};
}}

QLabel {{
    color: {COLORS["text_primary"]};
    font-size: 14px;
}}

QLineEdit {{
    background-color: {COLORS["background"]};
    border: 1px solid {COLORS["border"]};
    border-radius: 4px;
    padding: 8px 12px;
}}

QPushButton {{
    background-color: {COLORS["primary"]};
    color: #FFFFFF;
    border: none;
    border-radius: 4px;
    padding: 8px 20px;
}}

QPushButton:hover {{
    background-color: #1D4ED8;
}}

QPushButton#cancelBtn {{
    background-color: {COLORS["background"]};
    color: {COLORS["text_primary"]};
    border: 1px solid {COLORS["border"]};
}}
"""

API_KEY_WIZARD_STYLE = f"""
QDialog {{
    background-color: {COLORS["card"]};
}}

QLabel#welcomeLabel {{
    color: {COLORS["text_primary"]};
    font-size: 16px;
    font-weight: bold;
}}

QLabel#hintLabel {{
    color: {COLORS["text_secondary"]};
    font-size: 12px;
}}

QLineEdit {{
    background-color: {COLORS["background"]};
    border: 1px solid {COLORS["border"]};
    border-radius: 4px;
    padding: 10px 12px;
    font-size: 14px;
}}

QPushButton#startBtn {{
    background-color: {COLORS["primary"]};
    color: #FFFFFF;
    border: none;
    border-radius: 4px;
    padding: 10px 32px;
    font-size: 14px;
}}

QPushButton#startBtn:hover {{
    background-color: #1D4ED8;
}}

QPushButton#exitBtn {{
    background-color: {COLORS["background"]};
    color: {COLORS["text_primary"]};
    border: 1px solid {COLORS["border"]};
    border-radius: 4px;
    padding: 10px 32px;
    font-size: 14px;
}}
"""
