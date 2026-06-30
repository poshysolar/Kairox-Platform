"""Square-thumbnail game tile used by the Games page carousels."""

from __future__ import annotations

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QFrame, QLabel, QPushButton, QVBoxLayout, QWidget


class GameTile(QFrame):
    """A platform-style game card with thumbnail, title, and live metrics."""

    launch_requested = pyqtSignal(str)

    def __init__(self, project: dict[str, str]) -> None:
        super().__init__()
        self.project = project
        self.setObjectName("GameTile")
        self.setFixedWidth(188)

        thumbnail = QWidget()
        thumbnail.setObjectName("GameThumbnail")
        thumbnail.setFixedSize(168, 168)
        thumbnail.setStyleSheet(
            "QWidget#GameThumbnail {"
            f"background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 {project['accent']}, stop:1 #dbeafe);"
            "border-radius: 8px;"
            "border: 1px solid #c9d8ea;"
            "}"
        )

        icon = QLabel(project["genre"][:1].upper(), thumbnail)
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon.setGeometry(48, 42, 72, 72)
        icon.setStyleSheet(
            "background: rgba(255, 255, 255, 0.82);"
            "border-radius: 18px;"
            "color: #0d4ea6;"
            "font-size: 34px;"
            "font-weight: 800;"
        )

        title = QLabel(project["title"])
        title.setObjectName("GameTitle")
        title.setWordWrap(True)
        title.setFixedHeight(38)

        metrics = QLabel(f"Like {project['approval']}    Players {project['active_players']}")
        metrics.setObjectName("GameMetrics")

        play_button = QPushButton("Play")
        play_button.setObjectName("PrimaryButton")
        play_button.clicked.connect(lambda: self.launch_requested.emit(project["title"]))

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 12)
        layout.setSpacing(8)
        layout.addWidget(thumbnail, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        layout.addWidget(metrics)
        layout.addWidget(play_button)
