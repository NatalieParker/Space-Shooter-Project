# Space Shooter Project

Space Shooter is a desktop arcade game built with Python and Pygame Community Edition (`pygame-ce`). Pilot a spaceship through a meteor field, dodge incoming rocks, and fire lasers to clear a path. A collision ends the run.

## Install and run

Install [Python 3.10 or newer](https://www.python.org/downloads/) and [Git](https://git-scm.com/downloads). The commands below install the game’s dependency in a virtual environment.

### Windows (PowerShell)

```powershell
git clone https://github.com/NatalieParker/Space-Shooter-Project.git
cd Space-Shooter-Project
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install pygame-ce
.\.venv\Scripts\python.exe workspace/main.py
```

### macOS and Linux

```sh
git clone https://github.com/NatalieParker/Space-Shooter-Project.git
cd Space-Shooter-Project
python3 -m venv .venv
./.venv/bin/python -m pip install pygame-ce
./.venv/bin/python workspace/main.py
```

Run the launch command from the `Space-Shooter-Project` directory so the game can find its sprites in `workspace/assets/images/`.

## Controls

| Action | Input |
| --- | --- |
| Move the ship | WASD or arrow keys |
| Fire a laser | Tap Space |
| Quit | Close the game window |

Keep moving to dodge the falling meteors, or destroy them with lasers. When a meteor hits your ship, the game window closes. Run the launch command again to start another round.
