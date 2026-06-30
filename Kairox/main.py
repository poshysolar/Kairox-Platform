"""Kairox application entry point.

Run without arguments to open the desktop shell. The shell launches the Panda3D
experiences by re-running this entry point with a scene mode argument, which
keeps the GUI and 3D render loops cleanly separated.
"""

from __future__ import annotations

import argparse
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="Kairox prototype launcher")
    parser.add_argument("--mode", choices=["app", "game", "avatar", "studio"], default="app")
    parser.add_argument("--project", default="Skyline Sprint")
    args = parser.parse_args()

    if args.mode == "game":
        from kairox.panda.game_window import run_game

        run_game(args.project)
        return 0

    if args.mode == "avatar":
        from kairox.panda.avatar_window import run_avatar_preview

        run_avatar_preview()
        return 0

    if args.mode == "studio":
        from kairox.panda.studio_window import run_studio

        run_studio()
        return 0

    from PyQt6.QtWidgets import QApplication

    from kairox.app_controller import KairoxApp

    app = QApplication(sys.argv)
    app.setApplicationName("Kairox")
    window = KairoxApp()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
