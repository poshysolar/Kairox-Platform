# Kairox

Kairox is a Python desktop prototype that mimics the core flow of a Roblox-like platform: browse games, customize an avatar, open a creative studio, test a scene, and share a game listing.

## What Is Included

- PyQt6 desktop shell with a clean blue and soft-gray interface.
- Games tab with two horizontal carousel rows, square thumbnails, approval metrics, live-player metrics, and a Play action.
- Avatar tab with cosmetic controls and a Panda3D character preview.
- Integrated Studio tab with a ribbon bar, viewport mock, toolbox, explorer, properties panel, output console, and a Panda3D building scene.
- Studio scene controls for blocks, spheres, selection, movement, rotation, scale, delete, and Play Mode.
- Share dialog that stores game title, genre, info, public/private state, and timestamp in `shared_games.json`.

## Directory Structure

```text
Kairox/
  main.py
  requirements.txt
  kairox.spec
  build_exe.bat
  README.md
  kairox/
    __init__.py
    app_controller.py
    data.py
    theme.py
    widgets/
      __init__.py
      project_card.py
    panda/
      __init__.py
      avatar_window.py
      base_scene.py
      game_window.py
      studio_window.py
```

## Run In Development

From this folder:

```bat
python -m pip install -r requirements.txt
python main.py
```

## Build The Windows App

From this folder:

```bat
python -m PyInstaller --noconfirm kairox.spec
```

Or double-click:

```text
build_exe.bat
```

The compiled app will be created at:

```text
dist\Kairox\Kairox.exe
```

## Controls

Game window:

```text
WASD - move character
Esc  - close window
```

Avatar preview:

```text
C   - cycle body color
A   - toggle accessory
Esc - close window
```

Studio:

```text
B           - place block
N           - place sphere
Tab         - select next object
Delete      - remove selected object
Arrow keys  - move selected object on the grid
Q / E       - rotate selected object
+ / -       - scale selected object
P           - toggle Play Mode
WASD        - walk in Play Mode
Esc         - close window
```
