"""Ghost movement behaviours."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Protocol


Position = tuple[int, int]


class MazeNavigator(Protocol):
    """Small maze interface needed by ghosts."""

    def shortest_path(self, entry: Position, exit: Position) -> str:
        """Return the generator BFS path between two cells."""

    def step(self, position: Position, direction: str) -> Position:
        """Return the next position for a path direction."""

    def clamp_position(self, position: Position) -> Position:
        """Keep a position inside maze bounds."""


class Ghost(ABC):
    """Base class for grid-based ghosts."""

    def __init__(self, name: str, position: Position) -> None:
        """Create a ghost at its current maze-cell position."""
        self.name = name
        self.position = position

    @abstractmethod
    def next_move(
        self, player_position: Position, maze: MazeNavigator
    ) -> Position:
        """Return the ghost's next cell without changing its position."""

    def update(
        self, player_position: Position, maze: MazeNavigator
    ) -> Position:
        """Advance the ghost one cell and return its new position."""
        self.position = self.next_move(player_position, maze)
        return self.position

    def follow_path(self, target: Position, maze: MazeNavigator) -> Position:
        """Return one generator-BFS step towards ``target``."""
        path = maze.shortest_path(self.position, target)
        if not path:
            return self.position
        return maze.step(self.position, path[0])


class Blinky(Ghost):
    """Red ghost that follows the generator's shortest path to Pac-Man."""

    def __init__(self, position: Position) -> None:
        """Create Blinky at ``position``."""
        super().__init__(name="Blinky", position=position)

    def next_move(
        self, player_position: Position, maze: MazeNavigator
    ) -> Position:
        """Choose one step along the shortest available path to Pac-Man.

        The first letter of the path returned by the assigned package's BFS is
        the only direction Blinky needs for this game tick.
        """
        return self.follow_path(player_position, maze)


class Pinky(Ghost):
    """Tries to ambush Pac-Man by moving to where the player is heading."""

    def __init__(self, position: Position, look_ahead: int = 4) -> None:
        """Create Pinky and set how many player cells to predict ahead."""
        super().__init__(name="Pinky", position=position)
        self.look_ahead = max(0, look_ahead)
        self.player_direction: Position = (0, 0)

    def set_player_direction(self, direction: Position) -> None:
        """Store Pac-Man's latest movement direction, such as ``(1, 0)``."""
        if direction in ((0, -1), (1, 0), (0, 1), (-1, 0)):
            self.player_direction = direction

    def next_move(
        self, player_position: Position, maze: MazeNavigator
    ) -> Position:
        """Move one BFS step toward the predicted player position."""
        dx, dy = self.player_direction
        target = (
            player_position[0] + dx * self.look_ahead,
            player_position[1] + dy * self.look_ahead,
        )
        return self.follow_path(maze.clamp_position(target), maze)


class Inky(Ghost):
    """Unpredictable ghost whose movement depends on Blinky's position."""

    def __init__(
        self,
        position: Position,
        blinky_position: Position | None = None,
        look_ahead: int = 2,
    ) -> None:
        """Create Inky with Blinky's position and a look-ahead distance."""
        super().__init__(name="Inky", position=position)
        self.blinky_position = blinky_position or position
        self.look_ahead = max(0, look_ahead)
        self.player_direction: Position = (0, 0)

    def set_player_direction(self, direction: Position) -> None:
        """Store Pac-Man's latest cardinal movement direction."""
        if direction in ((0, -1), (1, 0), (0, 1), (-1, 0)):
            self.player_direction = direction

    def set_blinky_position(self, position: Position) -> None:
        """Store Blinky's latest maze-cell position for the target formula."""
        self.blinky_position = position

    def next_move(
        self, player_position: Position, maze: MazeNavigator
    ) -> Position:
        """Move toward Inky's vector target using one generator-BFS step."""
        dx, dy = self.player_direction
        ahead = (
            player_position[0] + dx * self.look_ahead,
            player_position[1] + dy * self.look_ahead,
        )
        target = (
            ahead[0] * 2 - self.blinky_position[0],
            ahead[1] * 2 - self.blinky_position[1],
        )
        return self.follow_path(maze.clamp_position(target), maze)


class Clyde(Ghost):
    """Chases Pac-Man when far away and retreats when close."""

    def __init__(
        self,
        position: Position,
        home_position: Position,
        chase_distance: int = 8,
    ) -> None:
        """Create Clyde with a corner to retreat to when Pac-Man is near."""
        super().__init__(name="Clyde", position=position)
        self.home_position = home_position
        self.chase_distance = max(0, chase_distance)

    def next_move(
        self, player_position: Position, maze: MazeNavigator
    ) -> Position:
        """Chase a distant player, otherwise take one step toward home."""
        distance = abs(self.position[0] - player_position[0])
        distance += abs(self.position[1] - player_position[1])
        target = player_position
        if distance <= self.chase_distance:
            target = maze.clamp_position(self.home_position)
        return self.follow_path(target, maze)
