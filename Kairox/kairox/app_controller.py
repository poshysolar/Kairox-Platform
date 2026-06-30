"""Main Kairox desktop controller.

This file owns the primary PyQt navigation shell and launches the Panda3D
experiences as separate processes. Keeping each 3D world in its own process
avoids mixing two event loops in one window and makes the prototype easier to
package with PyInstaller.
"""

from __future__ import annotations

import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QButtonGroup,
    QCheckBox,
    QComboBox,
    QDialog,
    QFormLayout,
    QFrame,
    QGridLayout,
    QHeaderView,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QScrollArea,
    QPushButton,
    QStackedWidget,
    QTableWidget,
    QTableWidgetItem,
    QTabWidget,
    QTextEdit,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)

from kairox.data import GENRES, PROJECTS, RECOMMENDED_PROJECTS
from kairox.theme import APP_STYLESHEET
from kairox.widgets.game_tile import GameTile
from kairox.widgets.project_card import ProjectCard


class KairoxApp(QMainWindow):
    """Top-level Kairox application window."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Kairox")
        self.resize(1180, 760)
        self.setMinimumSize(980, 640)
        self.setStyleSheet(APP_STYLESHEET)

        root = QWidget()
        root.setObjectName("Root")
        self.setCentralWidget(root)

        self.stack = QStackedWidget()
        sidebar = self._build_sidebar()

        layout = QHBoxLayout(root)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(sidebar)
        layout.addWidget(self.stack, 1)

        self.stack.addWidget(self._build_games_tab())
        self.stack.addWidget(self._build_avatar_tab())
        self.stack.addWidget(self._build_studio_tab())

    def _build_sidebar(self) -> QFrame:
        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(220)

        brand = QLabel("Kairox")
        brand.setObjectName("Brand")

        tagline = QLabel("Create. Play. Share.")
        tagline.setObjectName("Muted")

        buttons = [
            ("Games", 0),
            ("Avatar", 1),
            ("Studio", 2),
        ]
        group = QButtonGroup(self)
        group.setExclusive(True)

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(22, 24, 18, 24)
        layout.setSpacing(12)
        layout.addWidget(brand)
        layout.addWidget(tagline)
        layout.addSpacing(18)

        for label, index in buttons:
            button = QPushButton(label)
            button.setCheckable(True)
            button.setObjectName("NavButton")
            button.clicked.connect(lambda checked=False, i=index: self.stack.setCurrentIndex(i))
            group.addButton(button)
            layout.addWidget(button)
            if index == 0:
                button.setChecked(True)

        layout.addStretch(1)
        share = QPushButton("Share")
        share.setObjectName("PrimaryButton")
        share.clicked.connect(self._open_share_dialog)
        layout.addWidget(share)
        return sidebar

    def _page(self, title: str, subtitle: str) -> tuple[QWidget, QVBoxLayout]:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(34, 30, 34, 30)
        layout.setSpacing(18)

        heading = QLabel(title)
        heading.setObjectName("SectionTitle")
        sub = QLabel(subtitle)
        sub.setObjectName("Muted")
        sub.setWordWrap(True)

        layout.addWidget(heading)
        layout.addWidget(sub)
        return page, layout

    def _build_games_tab(self) -> QWidget:
        page, layout = self._page(
            "Games",
            "Browse featured experiences and jump into a lightweight 3D play window.",
        )

        layout.addWidget(self._build_game_row("Featured / Popular Games", PROJECTS))
        layout.addWidget(self._build_game_row("Recommended For You", RECOMMENDED_PROJECTS))

        layout.addStretch(1)
        return page

    def _build_game_row(self, title: str, projects: list[dict[str, str]]) -> QWidget:
        section = QWidget()
        layout = QVBoxLayout(section)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        label = QLabel(title)
        label.setStyleSheet("font-size: 18px; font-weight: 800; color: #172033;")
        layout.addWidget(label)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setFixedHeight(280)

        row = QWidget()
        row_layout = QHBoxLayout(row)
        row_layout.setContentsMargins(0, 0, 0, 0)
        row_layout.setSpacing(14)

        for project in projects:
            tile = GameTile(project)
            tile.launch_requested.connect(self._launch_game)
            row_layout.addWidget(tile)
        row_layout.addStretch(1)

        scroll.setWidget(row)
        layout.addWidget(scroll)
        return section

    def _build_avatar_tab(self) -> QWidget:
        page, layout = self._page(
            "Avatar Customization",
            "Preview a placeholder character and test quick cosmetic changes.",
        )

        panel = QFrame()
        panel.setObjectName("Panel")
        panel_layout = QHBoxLayout(panel)
        panel_layout.setContentsMargins(18, 18, 18, 18)
        panel_layout.setSpacing(18)

        preview = QLabel("3D avatar preview opens in a Panda3D window.")
        preview.setObjectName("Muted")
        preview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        preview.setMinimumHeight(260)
        preview.setStyleSheet("background: #f7fbff; border-radius: 8px;")

        controls = QVBoxLayout()
        open_preview = QPushButton("Open 3D Preview")
        open_preview.setObjectName("PrimaryButton")
        open_preview.clicked.connect(self._launch_avatar)
        controls.addWidget(open_preview)

        for label in ["Swap Shirt", "Swap Pants", "Cycle Accessory", "Blue", "Slate", "White"]:
            controls.addWidget(QPushButton(label))
        controls.addStretch(1)

        panel_layout.addWidget(preview, 1)
        panel_layout.addLayout(controls)
        layout.addWidget(panel)
        layout.addStretch(1)
        return page

    def _build_studio_tab(self) -> QWidget:
        page, layout = self._page(
            "Integrated Studio",
            "Build worlds with a ribbon toolbar, viewport, explorer, properties, toolbox, and output console.",
        )

        shell = QFrame()
        shell.setObjectName("StudioShell")
        shell_layout = QVBoxLayout(shell)
        shell_layout.setContentsMargins(0, 0, 0, 0)
        shell_layout.setSpacing(0)
        shell_layout.addWidget(self._build_ribbon_bar())

        body = QWidget()
        body_layout = QHBoxLayout(body)
        body_layout.setContentsMargins(12, 12, 12, 12)
        body_layout.setSpacing(12)
        body_layout.addWidget(self._build_toolbox_panel())
        body_layout.addLayout(self._build_viewport_stack(), 1)
        body_layout.addWidget(self._build_right_studio_panels())

        shell_layout.addWidget(body, 1)
        layout.addWidget(shell, 1)
        return page

    def _build_ribbon_bar(self) -> QWidget:
        ribbon = QFrame()
        ribbon.setObjectName("RibbonBar")
        layout = QVBoxLayout(ribbon)
        layout.setContentsMargins(12, 8, 12, 10)
        layout.setSpacing(8)

        tabs = QHBoxLayout()
        for name in ["Home", "Model", "Avatar", "Test", "View", "Plugins"]:
            button = QPushButton(name)
            button.setCheckable(True)
            if name == "Home":
                button.setChecked(True)
            tabs.addWidget(button)
        tabs.addStretch(1)
        layout.addLayout(tabs)

        tools = QHBoxLayout()
        tool_specs = [
            ("Select", "Cursor"),
            ("Move", "XYZ Arrows"),
            ("Scale", "Dots"),
            ("Rotate", "Rings"),
            ("Part", "Block menu"),
            ("Play", "Green triangle"),
            ("Play Here", "Spawn"),
            ("Run", "Script"),
        ]
        for title, hint in tool_specs:
            button = QPushButton(f"{title}\n{hint}")
            if title in {"Play", "Play Here", "Run"}:
                button.setObjectName("PrimaryButton")
            if title == "Play":
                button.clicked.connect(self._launch_studio)
            tools.addWidget(button)
        tools.addStretch(1)
        layout.addLayout(tools)
        return ribbon

    def _build_toolbox_panel(self) -> QWidget:
        panel = QFrame()
        panel.setObjectName("StudioPanel")
        panel.setFixedWidth(210)
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(10)

        title = QLabel("Toolbox")
        title.setObjectName("PanelTitle")
        search = QLineEdit()
        search.setPlaceholderText("Search assets")
        category = QComboBox()
        category.addItems(["Models", "Images", "Audio", "Plugins"])

        grid = QGridLayout()
        assets = ["Tree", "Car", "House", "Sword", "Coin", "Script"]
        for index, asset in enumerate(assets):
            item = QLabel(asset)
            item.setObjectName("ToolboxAsset")
            item.setAlignment(Qt.AlignmentFlag.AlignCenter)
            grid.addWidget(item, index // 2, index % 2)

        layout.addWidget(title)
        layout.addWidget(search)
        layout.addWidget(category)
        layout.addLayout(grid)
        layout.addStretch(1)
        return panel

    def _build_viewport_stack(self) -> QVBoxLayout:
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)
        layout.addWidget(self._build_viewport_panel(), 1)
        layout.addWidget(self._build_output_panel())
        return layout

    def _build_viewport_panel(self) -> QWidget:
        viewport = QFrame()
        viewport.setObjectName("Viewport")
        viewport.setMinimumHeight(360)
        viewport.setStyleSheet(
            "QFrame#Viewport {"
            "background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #cfe7ff, stop:0.42 #eaf4ff, stop:0.43 #d7dde6, stop:1 #f4f7fb);"
            "border: 1px solid #cbd9ea;"
            "border-radius: 8px;"
            "}"
        )

        layout = QGridLayout(viewport)
        layout.setContentsMargins(18, 18, 18, 18)

        badge = QLabel("Baseplate Grid")
        badge.setObjectName("ViewportBadge")
        layout.addWidget(badge, 0, 0, alignment=Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)

        cube = QLabel("Top\nFront\nRight")
        cube.setObjectName("ViewportBadge")
        cube.setAlignment(Qt.AlignmentFlag.AlignCenter)
        cube.setFixedSize(88, 70)
        layout.addWidget(cube, 0, 1, alignment=Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignTop)

        objects = QLabel(
            "Selected Part\n"
            "[blue outline]\n\n"
            "Blocks, spheres, characters, and placed marketplace assets appear here."
        )
        objects.setAlignment(Qt.AlignmentFlag.AlignCenter)
        objects.setStyleSheet(
            "color: #0d4ea6;"
            "font-size: 18px;"
            "font-weight: 750;"
            "border: 2px dashed #2f80ed;"
            "border-radius: 8px;"
            "background: rgba(255, 255, 255, 0.58);"
            "padding: 18px;"
        )
        layout.addWidget(objects, 1, 0, 1, 2)

        open_button = QPushButton("Open Functional 3D Studio")
        open_button.setObjectName("PrimaryButton")
        open_button.clicked.connect(self._launch_studio)
        layout.addWidget(open_button, 2, 0, 1, 2, alignment=Qt.AlignmentFlag.AlignCenter)
        return viewport

    def _build_output_panel(self) -> QWidget:
        panel = QFrame()
        panel.setObjectName("StudioPanel")
        panel.setFixedHeight(130)
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(12, 10, 12, 12)

        title = QLabel("Output")
        title.setObjectName("PanelTitle")
        console = QTextEdit()
        console.setObjectName("OutputConsole")
        console.setReadOnly(True)
        console.setPlainText(
            "[Log] Studio initialized.\n"
            "[Log] Baseplate loaded with directional sun light.\n"
            "[Warning] No published game thumbnail has been selected.\n"
            "[Error] ExampleScript.lua:12 attempted to index nil value."
        )
        layout.addWidget(title)
        layout.addWidget(console)
        return panel

    def _build_right_studio_panels(self) -> QWidget:
        column = QWidget()
        column.setFixedWidth(270)
        layout = QVBoxLayout(column)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)
        layout.addWidget(self._build_explorer_panel(), 1)
        layout.addWidget(self._build_properties_panel(), 1)
        return column

    def _build_explorer_panel(self) -> QWidget:
        panel = QFrame()
        panel.setObjectName("StudioPanel")
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(12, 12, 12, 12)
        title = QLabel("Explorer")
        title.setObjectName("PanelTitle")

        tree = QTreeWidget()
        tree.setHeaderHidden(True)
        services = {
            "Workspace": ["Camera", "Baseplate", "Block_1", "Sphere_1"],
            "Players": ["LocalPlayer"],
            "ReplicatedStorage": ["SharedAssets"],
            "ServerStorage": ["PrivateAssets"],
            "ServerScriptService": ["MainGameScript"],
            "StarterGui": ["HUD", "MainMenu"],
        }
        for service, children in services.items():
            root = QTreeWidgetItem([service])
            tree.addTopLevelItem(root)
            for child in children:
                root.addChild(QTreeWidgetItem([child]))
            root.setExpanded(service in {"Workspace", "ServerScriptService"})

        layout.addWidget(title)
        layout.addWidget(tree)
        return panel

    def _build_properties_panel(self) -> QWidget:
        panel = QFrame()
        panel.setObjectName("StudioPanel")
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(12, 12, 12, 12)

        title = QLabel("Properties")
        title.setObjectName("PanelTitle")
        table = QTableWidget(10, 2)
        table.setHorizontalHeaderLabels(["Property", "Value"])
        table.verticalHeader().setVisible(False)
        table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        table.setAlternatingRowColors(True)

        rows = [
            ("Name", "Block_1"),
            ("Parent", "Workspace"),
            ("Color", "#2f80ed"),
            ("Material", "Plastic"),
            ("Transparency", "0.0"),
            ("Position", "0, 0, 0.5"),
            ("Size", "4, 1, 4"),
            ("Anchored", "True"),
            ("CanCollide", "True"),
            ("Script", "TouchHandler"),
        ]
        for row, (name, value) in enumerate(rows):
            table.setItem(row, 0, QTableWidgetItem(name))
            table.setItem(row, 1, QTableWidgetItem(value))

        layout.addWidget(title)
        layout.addWidget(table)
        return panel

    def _launch_game(self, project_name: str) -> None:
        self._launch_scene(["--mode", "game", "--project", project_name])

    def _launch_avatar(self) -> None:
        self._launch_scene(["--mode", "avatar"])

    def _launch_studio(self) -> None:
        self._launch_scene(["--mode", "studio"])

    def _launch_scene(self, args: list[str]) -> None:
        entry = Path(__file__).resolve().parents[1] / "main.py"
        if getattr(sys, "frozen", False):
            command = [sys.executable, *args]
        else:
            command = [sys.executable, str(entry), *args]
        subprocess.Popen(command, cwd=entry.parent)

    def _open_share_dialog(self) -> None:
        dialog = ShareDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self._save_shared_game(dialog.payload())
            QMessageBox.information(self, "Shared", "Your Kairox game listing has been saved locally for this demo.")

    def _save_shared_game(self, payload: dict[str, str | bool]) -> None:
        output_path = Path(__file__).resolve().parents[1] / "shared_games.json"
        existing: list[dict[str, str | bool]] = []
        if output_path.exists():
            existing = json.loads(output_path.read_text(encoding="utf-8"))
        existing.append(payload)
        output_path.write_text(json.dumps(existing, indent=2), encoding="utf-8")


class ShareDialog(QDialog):
    """Collects the metadata needed to share a game in the platform."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Share Game")
        self.setMinimumWidth(420)

        self.title_input = QLineEdit()
        self.genre_input = QComboBox()
        self.genre_input.addItems(GENRES)
        self.info_input = QTextEdit()
        self.info_input.setMinimumHeight(120)
        self.public_input = QCheckBox("Public")
        self.public_input.setChecked(True)

        form = QFormLayout()
        form.addRow("Game title", self.title_input)
        form.addRow("Genre", self.genre_input)
        form.addRow("Info", self.info_input)
        form.addRow("", self.public_input)

        cancel = QPushButton("Cancel")
        cancel.clicked.connect(self.reject)
        submit = QPushButton("Share")
        submit.setObjectName("PrimaryButton")
        submit.clicked.connect(self._submit)

        actions = QHBoxLayout()
        actions.addStretch(1)
        actions.addWidget(cancel)
        actions.addWidget(submit)

        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addLayout(actions)

    def _submit(self) -> None:
        if not self.title_input.text().strip():
            QMessageBox.warning(self, "Missing title", "Add a game title before sharing.")
            return
        self.accept()

    def payload(self) -> dict[str, str | bool]:
        return {
            "title": self.title_input.text().strip(),
            "genre": self.genre_input.currentText(),
            "info": self.info_input.toPlainText().strip(),
            "public": self.public_input.isChecked(),
            "shared_at": datetime.now().isoformat(timespec="seconds"),
        }
