"""Project card widget used by the Games dashboard."""

from __future__ import annotations

from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout


class ProjectCard(QFrame):
    """Compact game tile with a launch action."""

    launch_requested = pyqtSignal(str)

    def __init__(self, project: dict[str, str]) -> None:
        super().__init__()
        self.project = project
        self.setObjectName("ProjectCard")

        title = QLabel(project["title"])
        title.setStyleSheet("font-size: 18px; font-weight: 750;")

        meta = QLabel(f'{project["genre"]}  |  Players {project["players"]}')
        meta.setObjectName("Muted")

        description = QLabel(project["description"])
        description.setWordWrap(True)
        description.setObjectName("Muted")

        play_button = QPushButton("Play")
        play_button.setObjectName("PrimaryButton")
        play_button.clicked.connect(lambda: self.launch_requested.emit(project["title"]))

        text_layout = QVBoxLayout()
        text_layout.addWidget(title)
        text_layout.addWidget(meta)
        text_layout.addWidget(description)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(14)
        layout.addLayout(text_layout, 1)
        layout.addWidget(play_button)
