"""Integrated Studio creative scene."""

from __future__ import annotations

from direct.gui.OnscreenText import OnscreenText
from direct.task import Task
from panda3d.core import TextNode, Vec3

from kairox.panda.base_scene import KairoxScene


class StudioWindow(KairoxScene):
    """Prototype building environment with basic placement and Play Mode."""

    def __init__(self) -> None:
        super().__init__("Kairox - Integrated Studio")
        self.objects = []
        self.selected_index = -1
        self.play_mode = False
        self.keys = {"w": False, "a": False, "s": False, "d": False}
        self.script_by_object: dict[str, str] = {}

        self.add_ground()
        self.add_grid(14)
        self.player = self.make_block(Vec3(0, -6, 0.7), (0.08, 0.39, 0.88, 1))
        self.player.setScale(0.55, 0.55, 1.15)
        self.player.hide()

        self.help_text = OnscreenText(
            text=self._help_text(),
            pos=(-1.31, 0.91),
            align=TextNode.ALeft,
            scale=0.044,
            fg=(0.08, 0.19, 0.34, 1),
        )
        self.status_text = OnscreenText(
            text="Studio Mode",
            pos=(1.25, 0.91),
            align=TextNode.ARight,
            scale=0.052,
            fg=(0.08, 0.39, 0.88, 1),
        )

        self._seed_scene()
        self._bind_controls()
        self.taskMgr.add(self._update, "studio-update")

    def _seed_scene(self) -> None:
        self._add_block(Vec3(0, 0, 0.5))
        self._add_block(Vec3(2, 1, 0.5))
        self._add_sphere(Vec3(-2, 1, 1.0))

    def _bind_controls(self) -> None:
        self.accept("escape", self.userExit)
        self.accept("b", lambda: self._add_block(self._next_position()))
        self.accept("n", lambda: self._add_sphere(self._next_position()))
        self.accept("tab", self._select_next)
        self.accept("delete", self._delete_selected)
        self.accept("p", self._toggle_play_mode)
        self.accept("arrow_left", lambda: self._move_selected(Vec3(-1, 0, 0)))
        self.accept("arrow_right", lambda: self._move_selected(Vec3(1, 0, 0)))
        self.accept("arrow_up", lambda: self._move_selected(Vec3(0, 1, 0)))
        self.accept("arrow_down", lambda: self._move_selected(Vec3(0, -1, 0)))
        self.accept("q", lambda: self._rotate_selected(-15))
        self.accept("e", lambda: self._rotate_selected(15))
        self.accept("+", lambda: self._scale_selected(1.1))
        self.accept("=", lambda: self._scale_selected(1.1))
        self.accept("-", lambda: self._scale_selected(0.9))
        for key in self.keys:
            self.accept(key, self._set_key, [key, True])
            self.accept(f"{key}-up", self._set_key, [key, False])

    def _help_text(self) -> str:
        return (
            "Studio Controls\n"
            "B block | N sphere | Tab select | Delete remove\n"
            "Arrow keys move | Q/E rotate | +/- scale\n"
            "P toggles Play Mode | WASD walks in Play Mode"
        )

    def _next_position(self) -> Vec3:
        offset = len(self.objects) % 7 - 3
        row = len(self.objects) // 7
        return Vec3(offset * 1.6, row * 1.6, 0.7)

    def _add_block(self, pos: Vec3) -> None:
        node = self.make_block(pos, (0.18, 0.62, 0.95, 1))
        node.setName(f"Block_{len(self.objects) + 1}")
        self._register_object(node)

    def _add_sphere(self, pos: Vec3) -> None:
        node = self.make_sphere(pos + Vec3(0, 0, 0.35), (0.96, 0.76, 0.18, 1))
        node.setName(f"Sphere_{len(self.objects) + 1}")
        self._register_object(node)

    def _register_object(self, node) -> None:
        self.objects.append(node)
        self.script_by_object[node.getName()] = (
            "-- Attached Lua-like script\n"
            "onTouched(function(player)\n"
            f"    print(player.name .. ' touched {node.getName()}')\n"
            "end)\n"
        )
        self.selected_index = len(self.objects) - 1
        self._refresh_selection()

    def _select_next(self) -> None:
        if not self.objects:
            return
        self.selected_index = (self.selected_index + 1) % len(self.objects)
        self._refresh_selection()

    def _delete_selected(self) -> None:
        selected = self._selected()
        if selected is None:
            return
        self.script_by_object.pop(selected.getName(), None)
        selected.removeNode()
        self.objects.pop(self.selected_index)
        self.selected_index = min(self.selected_index, len(self.objects) - 1)
        self._refresh_selection()

    def _move_selected(self, delta: Vec3) -> None:
        if self.play_mode:
            return
        selected = self._selected()
        if selected is not None:
            selected.setPos(selected.getPos() + delta)

    def _rotate_selected(self, degrees: float) -> None:
        selected = self._selected()
        if selected is not None and not self.play_mode:
            selected.setH(selected.getH() + degrees)

    def _scale_selected(self, factor: float) -> None:
        selected = self._selected()
        if selected is not None and not self.play_mode:
            selected.setScale(selected.getScale() * factor)

    def _selected(self):
        if self.selected_index < 0 or self.selected_index >= len(self.objects):
            return None
        return self.objects[self.selected_index]

    def _refresh_selection(self) -> None:
        for node in self.objects:
            node.setColorScale(1, 1, 1, 1)
        selected = self._selected()
        if selected is None:
            self.status_text.setText("No selection")
            return
        selected.setColorScale(1.2, 1.2, 1.2, 1)
        self.status_text.setText(f"Selected: {selected.getName()}")

    def _toggle_play_mode(self) -> None:
        self.play_mode = not self.play_mode
        if self.play_mode:
            self.player.setPos(0, -6, 0.7)
            self.player.show()
            self.status_text.setText("Play Mode")
        else:
            self.player.hide()
            self._refresh_selection()

    def _set_key(self, key: str, value: bool) -> None:
        self.keys[key] = value

    def _update(self, task: Task) -> int:
        if self.play_mode:
            self._update_player(globalClock.getDt())
        else:
            self.camera.setPos(0, -18, 10)
            self.camera.lookAt(0, 0, 1)
        return Task.cont

    def _update_player(self, dt: float) -> None:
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
            self.player.setPos(self.player.getPos() + move * 5.2 * dt)
        self.camera.setPos(self.player.getX(), self.player.getY() - 10, 6)
        self.camera.lookAt(self.player)


def run_studio() -> None:
    StudioWindow().run()
