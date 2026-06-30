"""Playable Kairox project scene."""

from __future__ import annotations

from direct.gui.OnscreenText import OnscreenText
from direct.task import Task
from panda3d.core import TextNode, Vec3

from kairox.panda.base_scene import KairoxScene


class GameWindow(KairoxScene):
    """Small character movement demo launched from the Games tab."""

    def __init__(self, project_name: str) -> None:
        super().__init__(f"Kairox - {project_name}")
        self.project_name = project_name
        self.keys = {"w": False, "a": False, "s": False, "d": False}
        self.add_ground()
        self.add_grid(10)
        self._build_level()
        self._bind_controls()
        self.taskMgr.add(self._update, "game-update")

        OnscreenText(
            text=f"{project_name}\nWASD to move, Esc to close",
            pos=(-1.28, 0.88),
            align=TextNode.ALeft,
            scale=0.055,
            fg=(0.08, 0.19, 0.34, 1),
        )

    def _build_level(self) -> None:
        self.player = self.make_block(Vec3(0, 0, 0.65), (0.08, 0.39, 0.88, 1))
        self.player.setScale(0.65, 0.65, 1.2)

        for index, pos in enumerate([(-4, 2, 0.45), (-1, 4, 0.45), (3, 3, 0.45), (5, -1, 0.45)]):
            block = self.make_block(Vec3(*pos), (0.18, 0.62, 0.95, 1))
            block.setScale(1.3, 1.3, 0.45 + index * 0.08)

        goal = self.make_sphere(Vec3(6, 5, 1.1), (0.96, 0.76, 0.18, 1))
        goal.setName("Goal")

    def _bind_controls(self) -> None:
        self.accept("escape", self.userExit)
        for key in self.keys:
            self.accept(key, self._set_key, [key, True])
            self.accept(f"{key}-up", self._set_key, [key, False])

    def _set_key(self, key: str, value: bool) -> None:
        self.keys[key] = value

    def _update(self, task: Task) -> int:
        dt = globalClock.getDt()
        move = Vec3(0, 0, 0)
        if self.keys["w"]:
            move.y += 1
        if self.keys["s"]:
            move.y -= 1
        if self.keys["a"]:
            move.x -= 1
        if self.keys["d"]:
            move.x += 1
        if move.lengthSquared() > 0:
            move.normalize()
            self.player.setPos(self.player.getPos() + move * 5.0 * dt)
        self.camera.setPos(self.player.getX(), self.player.getY() - 13, 7)
        self.camera.lookAt(self.player)
        return Task.cont


def run_game(project_name: str) -> None:
    GameWindow(project_name).run()
