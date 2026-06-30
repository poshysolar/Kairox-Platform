"""Shared Panda3D scene utilities."""

from __future__ import annotations

from direct.showbase.ShowBase import ShowBase
from panda3d.core import AmbientLight, CardMaker, DirectionalLight, Vec3, WindowProperties


class KairoxScene(ShowBase):
    """Base scene with common camera, lighting, and helper geometry."""

    def __init__(self, title: str) -> None:
        super().__init__()
        self.disableMouse()
        props = WindowProperties()
        props.setTitle(title)
        props.setSize(1120, 720)
        self.win.requestProperties(props)
        self.setBackgroundColor(0.88, 0.93, 0.98, 1)
        self._add_lighting()
        self.camera.setPos(0, -18, 9)
        self.camera.lookAt(0, 0, 1.5)

    def _add_lighting(self) -> None:
        ambient = AmbientLight("soft ambient")
        ambient.setColor((0.55, 0.62, 0.72, 1))
        self.render.setLight(self.render.attachNewNode(ambient))

        sun = DirectionalLight("cool key")
        sun.setColor((0.82, 0.9, 1, 1))
        sun_node = self.render.attachNewNode(sun)
        sun_node.setHpr(-40, -55, 0)
        self.render.setLight(sun_node)

    def add_ground(self, size: float = 48.0) -> None:
        card = CardMaker("ground")
        card.setFrame(-size, size, -size, size)
        ground = self.render.attachNewNode(card.generate())
        ground.setP(-90)
        ground.setZ(-0.02)
        ground.setColor(0.78, 0.84, 0.91, 1)

    def add_grid(self, radius: int = 12) -> None:
        for i in range(-radius, radius + 1):
            x_line = self.loader.loadModel("models/box")
            x_line.reparentTo(self.render)
            x_line.setScale(0.015, radius, 0.01)
            x_line.setPos(i, 0, 0.01)
            x_line.setColor(0.66, 0.74, 0.84, 1)

            y_line = self.loader.loadModel("models/box")
            y_line.reparentTo(self.render)
            y_line.setScale(radius, 0.015, 0.01)
            y_line.setPos(0, i, 0.012)
            y_line.setColor(0.66, 0.74, 0.84, 1)

    def make_block(self, position: Vec3, color: tuple[float, float, float, float]):
        block = self.loader.loadModel("models/box")
        block.reparentTo(self.render)
        block.setPos(position)
        block.setScale(1, 1, 1)
        block.setColor(*color)
        return block

    def make_sphere(self, position: Vec3, color: tuple[float, float, float, float]):
        sphere = self.loader.loadModel("models/smiley")
        sphere.reparentTo(self.render)
        sphere.setPos(position)
        sphere.setScale(0.65)
        sphere.setColor(*color)
        return sphere
