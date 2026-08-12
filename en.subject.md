# Pac-Man — Ghosts! More ghosts!

> **Summary:** Recreate the famous arcade game Pac-Man! *(Subject version 1.4)*

In this project you will create a complete and playable Pac-Man game in **Python**, using
object-oriented programming, a simple graphical library (MLX or similar), and a modular,
reusable architecture.

---

## 1. General Rules

- The project must be written in **Python 3.10 or later**.
- The code must adhere to the **flake8** coding standard.
- Functions should handle exceptions gracefully to avoid crashes:
  - Use `try`/`except` blocks to manage potential errors.
  - Prefer context managers for resources like files or connections to ensure automatic cleanup.
  - If the program crashes due to unhandled exceptions during the review, it is considered non-functional.
- All resources (file handles, network connections, …) must be properly managed to prevent leaks.
- The code must include **type hints** for function parameters, return types, and variables where
  applicable (using the `typing` module). Use **mypy** for static type checking — all functions must
  pass mypy without errors.
- Include **docstrings** in functions and classes following PEP 257 (e.g., Google or NumPy style) to
  document purpose, parameters, and returns.

### Makefile

Include a Makefile to automate common tasks, with the following mandatory rules:

| Rule | Purpose |
|------|---------|
| `install` | Install project dependencies (pip, uv, pipx, or any other package manager). |
| `run` | Execute the main script of the project. |
| `debug` | Run the main script in debug mode using Python's built-in debugger (e.g., pdb). |
| `clean` | Remove temporary files or caches (`__pycache__`, `.mypy_cache`, …). |
| `lint` | Run `flake8 .` and `mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs` |
| `lint-strict` *(optional)* | Run `flake8 .` and `mypy . --strict` |

### Additional Guidelines

- Create test programs to verify project functionality (not submitted or graded). Use frameworks
  like `pytest` or `unittest`, covering edge cases.
- Include a `.gitignore` file to exclude Python artifacts.
- Recommended: use virtual environments (e.g., `venv` or `conda`) for dependency isolation.

---

## 2. Mandatory Part

The game must support:

- A custom configuration via a file (**JSON with comments**) to set game parameters.
- **Robust error handling — no crash!**
- Level generation based on an external **'A-Maze-ing' package** (not yours!).
- A **persistent highscore system** of your choice (stored in a json file in the project, saved to disk, etc.).
- A polished **graphical UI** with main menu, game view, and game-over handling.
- A **cheat mode** for evaluation purposes.
- Deployment to a public gaming platform (Steam/Itch.io or similar) for demonstration.

### Game Loop

```
Main Menu → Start game → Win or Lose → Enter name for highscore → Back to Main Menu
```

---

## 3. Detailed Specifications

### 3.1 Usage

The program must be launched from the command line as follows:

```console
$> python3 pac-man.py config.json
```

- It must take **exactly one argument**: a configuration file. The filename does not matter,
  but the file must be a JSON file.
- Any error (missing file, invalid value, missing key) must be handled cleanly with clear
  messages, **never with a Python traceback**.

### 3.2 Configuration file

The config file uses JSON. In addition to the standard JSON format, you must handle
**comments**: lines starting with `#` are comments and must be ignored. You may also support
additional comment styles (e.g., C or C++).

The exact structure is up to you, but document your keys and provide robust defaults.

Suggested keys (names are indicative):

- `highscore_filename`
- `level` — array of multiple levels
- `width`, `height` — for each level
- `lives`: 3
- `pacgum`: 42
- `points_per_pacgum`: 10
- `points_per_super_pacgum`: 50
- `points_per_ghost`: 200
- `seed`: 42
- `level_max_time`: 90

### 3.3 Faulty config handling

- On missing or invalid values: **clamp to safe defaults, log a clear message, and continue.**
- Unknown keys must be ignored.
- **No traceback.**
- ⚠️ The game configuration will be updated (modified) during the defense.

### 3.4 Maze generator integration

**You must not write your own generator.**

At project start, you are assigned an *A-Maze-ing* package from another group:

- You must use their package **as-is, without modifying it**. The assigned package will be
  re-installed during your peer review.
- Your loader must **adapt to their interface**, not the opposite.
- The parameter `PERFECT` will be set to `False` to produce Pac-Man-compatible corridors
  (see A-Maze-ing subject).
- If the generator fails, you must handle the error cleanly.

### 3.5 Highscore system

You must implement a **persistent highscore system**. The exact implementation is up to you.

It must:

- Be stored as you choose (e.g., json file in the project, on disk, etc.).
- Be robust to file errors (missing file, invalid format, etc.).
- Handle player names (max **10 characters**, alphanumeric and spaces only).
- Handle scores (non-negative integers).
- Keep the **top 10** highscores, with player names and scores.
- Load highscores at game start and save them at game end.
- Allow players to enter their name when they end the game (win or lose).
- Display highscores in the main menu.

---

## 4. Game Specifications

### 4.1 Level structure

- A maze with walls and corridors, generated by the assigned A-Maze-ing package.
- The **first level** uses a maze generated with a **fixed seed (e.g., 42)**; each subsequent
  level uses a **randomly generated** maze.
- Pacgums (small dots) in most corridors.
- Super-pacgums (power pellets) in the **4 corners** of the maze.
- **4 ghosts**, one in each corner of the maze.
- The **player starts in the middle** of the maze.

### 4.2 Player

- Can move through corridors only (no walls).
- Can move in 4 directions (up, down, left, right) using arrow keys or WASD.
- Starts with **3 lives**.
- Loses a life when touched by a ghost.
- Respawns in the middle of the maze after losing a life.
- Game over when all lives are lost.
- Wins the level when all pacgums are eaten.
- Wins the game when all levels are completed.
- Eating a pacgum increases the score by **X** points.
- Eating a super-pacgum increases the score by **Y** points and makes ghosts edible for a short time.
- Eating an edible ghost increases the score by **Z** points.

### 4.3 Ghosts

- Move autonomously through corridors.
- **Chase the player when not edible.** It's up to you to define the chase behavior
  (distance-based, random, etc.).
- **Run away from the player when edible.**
- Respawn to their corner after a while when eaten (e.g., after 5 or 10 seconds).

### 4.4 Pacgums and Super-pacgums

- Pacgums are small dots placed in most corridors.
- Super-pacgums (power pellets) are larger dots placed in the 4 corners of the maze.
- Eating a pacgum increases the score by **X** points.
- Eating a super-pacgum increases the score by **Y** points and makes ghosts edible for a short time.

### 4.5 Cheat mode

- Can be activated to facilitate peer review.
- Suggested features:
  - Invincibility (no life lost; ghosts cannot eat the player).
  - Level skip (immediately win the current level).
  - Ghost freeze (ghosts stop moving).
  - Extra lives (add extra lives to the player).
  - Increased speed (player moves faster).
  - Any other feature that may be useful.

The cheat mode is for peer review purposes — it must genuinely help the reviewer test all
features of your game easily.

### 4.6 Scoring

- The score increases when:
  - Eating a pacgum (**+X** points).
  - Eating a super-pacgum (**+Y** points).
  - Eating an edible ghost (**+Z** points).
- The score never decreases.

### 4.7 Game progression

- The game consists of multiple levels (**at least 10**).
- Each level has a **time limit** (e.g., 90 seconds).
- If the time limit is reached, you decide what happens (restart the level, end the game, etc.).
- If the player completes a level, they move to the next level.
- The player keeps their score and remaining lives between levels.
- The game ends when all levels are completed or when the player loses all lives.
- The player can **pause and resume** the game.
- When the game ends (win or lose), the final score is displayed, and the player can enter
  their name to save the highscore.
- After the game ends, the player is returned to the main menu.

### 4.8 User Interface

**Main Menu:**
- Start Game — start a new game.
- View Highscores — display the Top 10 scores with player names.
- Instructions — show the game controls and rules.
- Exit — close the game application.

**In-Game HUD (always visible during gameplay):**
- Current score
- Remaining lives
- Current level
- Remaining time for the level

**Pause Menu:**
- Resume the game
- Return to the main menu

**Game Over Screen:**
- Display the final score.
- Prompt the player to enter their name to save the score in the highscores list.

**Victory Screen:**
- Display the final score and a congratulatory message.
- Prompt the player to enter their name to save the score in the highscores list.

---

## 5. Deliverables (Project Packaging)

- A complete game that can be **installed and launched from a public platform** (e.g., Steam or
  Itch.io) as a free but unlisted/private build.
- The packaged game must be **fully functional**.
- Provide minimal in-package instructions (controls, options, configuration).
- The Git repository must contain the full source and the **packaging script/spec at the root**.
- You may be asked to regenerate the package during the peer review.
