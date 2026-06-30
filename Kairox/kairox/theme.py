"""Shared visual styling for the PyQt application."""

APP_STYLESHEET = """
* {
    font-family: "Segoe UI", "Inter", Arial, sans-serif;
    font-size: 14px;
}

QMainWindow, QWidget#Root {
    background: #eef3f8;
    color: #172033;
}

QFrame#Sidebar {
    background: #ffffff;
    border-right: 1px solid #d9e2ee;
}

QLabel#Brand {
    color: #0d4ea6;
    font-size: 25px;
    font-weight: 800;
}

QLabel#SectionTitle {
    color: #172033;
    font-size: 24px;
    font-weight: 750;
}

QLabel#Muted {
    color: #617089;
}

QPushButton {
    background: #ffffff;
    border: 1px solid #d6e0eb;
    border-radius: 8px;
    color: #172033;
    padding: 9px 12px;
}

QPushButton:hover {
    border-color: #7eb4ff;
    background: #f7fbff;
}

QPushButton:pressed {
    background: #e6f1ff;
}

QPushButton#PrimaryButton {
    background: #1769e0;
    border-color: #1769e0;
    color: #ffffff;
    font-weight: 700;
}

QPushButton#PrimaryButton:hover {
    background: #0f5fd0;
}

QPushButton#NavButton {
    border: 0;
    border-radius: 8px;
    text-align: left;
    padding: 11px 14px;
    color: #41506a;
}

QPushButton#NavButton:checked {
    background: #e7f1ff;
    color: #0d4ea6;
    font-weight: 700;
}

QFrame#Panel, QFrame#ProjectCard {
    background: #ffffff;
    border: 1px solid #dce5f0;
    border-radius: 8px;
}

QFrame#GameTile {
    background: #ffffff;
    border: 1px solid #dce5f0;
    border-radius: 8px;
}

QFrame#GameTile:hover {
    border-color: #8abaff;
    background: #f9fcff;
}

QLabel#GameTitle {
    color: #172033;
    font-weight: 750;
}

QLabel#GameMetrics {
    color: #66748a;
    font-size: 12px;
}

QFrame#StudioShell, QFrame#StudioPanel, QFrame#RibbonBar, QFrame#Viewport {
    background: #ffffff;
    border: 1px solid #dce5f0;
    border-radius: 8px;
}

QFrame#RibbonBar {
    border-radius: 0;
}

QLabel#PanelTitle {
    color: #172033;
    font-size: 13px;
    font-weight: 750;
}

QLabel#ToolboxAsset {
    background: #f7fbff;
    border: 1px solid #dce5f0;
    border-radius: 8px;
    padding: 10px;
}

QLabel#ViewportBadge {
    background: rgba(255, 255, 255, 0.86);
    border: 1px solid #c9d8ea;
    border-radius: 6px;
    padding: 4px 7px;
    color: #0d4ea6;
    font-weight: 700;
}

QTextEdit#OutputConsole {
    background: #f9fbfe;
    color: #28354a;
    border-radius: 8px;
}

QLineEdit, QTextEdit, QComboBox {
    background: #ffffff;
    border: 1px solid #ced9e8;
    border-radius: 8px;
    padding: 8px;
}

QTextEdit {
    font-family: "Cascadia Mono", Consolas, monospace;
}

QCheckBox {
    spacing: 8px;
}
"""
