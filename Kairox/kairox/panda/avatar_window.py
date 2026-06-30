"""Avatar preview scene."""

from __future__ import annotations

from direct.gui.OnscreenText import OnscreenText
from direct.task import Task
from panda3d.core import TextNode, Vec3

from kairox.panda.base_scene import KairoxScene


class AvatarPreview(KairoxScene):
    """Simple placeholder character viewer with cosmetic cycling."""

    def __init__(self) -> None:
        super().__init__("Kairox - Avatar Preview")
        self.palette = [
            (0.08, 0.39, 0.88, 1),
            (0.18, 0.62, 0.95, 1),
            (0.95, 0.97, 1.0, 1),
            (0.13, 0.18, 0.28, 1),
        ]
        self.color_index = 0
        self.add_ground(16)
        self.avatar_root = self.render.attachNewNode("avatar")
        self._build_avatar()
        self._bind_controls()
        self.taskMgr.add(self._spin, "avatar-spin")
        OnscreenText(
            text="Avatar Preview\nC changes colors, A toggles accessory, Esc closes",
            pos=(-1.28, 0.88),
            align=TextNode.ALeft,
            scale=0.055,
            fg=(0.08, 0.19, 0.34, 1),
        )

    def _build_avatar(self) -> None:
        self.body = self.make_block(Vec3(0, 0, 1.5), self.palette[0])
        self.body.reparentTo(self.avatar_root)
        self.body.setScale(0.8, 0.45, 1.1)

        head = self.make_sphere(Vec3(0, 0, 2.95), (0.94, 0.86, 0.72, 1))
        head.reparentTo(self.avatar_root)
        head.setScale(0.52)

        for x in (-0.95, 0.95):
            arm = self.make_block(Vec3(x, 0, 1.55), (0.95, 0.97, 1, 1))
            arm.reparentTo(self.avatar_root)
            arm.setScale(0.22, 0.28, 0.9)

        for x in (-0.35, 0.35):
            leg = self.make_block(Vec3(x, 0, 0.45), (0.13, 0.18, 0.28, 1))
            leg.reparentTo(self.avatar_root)
            leg.setScale(0.28, 0.32, 0.75)

        self.accessory = self.make_block(Vec3(0, 0.08, 3.48), (0.08, 0.19, 0.34, 1))
        self.accessory.reparentTo(self.avatar_root)
        self.accessory.setScale(0.7, 0.5, 0.12)

    def _bind_controls(self) -> None:
        self.accept("escape", self.userExit)
        self.accept("c", self._cycle_color)
        self.accept("a", self._toggle_accessory)

    def _cycle_color(self) -> None:
        self.color_index = (self.color_index + 1) % len(self.palette)
        self.body.setColor(*self.palette[self.color_index])

    def _toggle_accessory(self) -> None:
        self.accessory.hide() if not self.accessory.isHidden() else self.accessory.show()

    def _spin(self, task: Task) -> int:
        self.avatar_root.setH(self.avatar_root.getH() + globalClock.getDt() * 28)
        return Task.cont


def run_avatar_preview() -> None:
    AvatarPreview().run()
