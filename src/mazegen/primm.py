"""Randomized Prim's algorithm maze generator."""

import random

from .maze_generator import Grid, Point
from .post_processing import PostProcessor, can_open_without_large_area


class PrimGenerator:
    """Carve maze passages using randomized Prim's frontier expansion."""

    def __init__(
        self,
        grid: Grid,
        seed: int | None = None,
        generation_steps: list[tuple[Point, Point]] | None = None,
    ) -> None:
        """Initialize the Prim generator with target grid, seed, and trace."""
        self.grid = grid
        self.rng = random.Random(seed)
        self.visited: set[Point] = set()
        self.generation_steps = generation_steps

    def open_passage(self, point1: Point, point2: Point) -> None:
        """Open a passage between adjacent cells and record the step."""
        was_open = self.grid.is_open_passage(point1, point2)
        if self.grid.open_passage(point1, point2) and not was_open:
            if self.generation_steps is not None:
                self.generation_steps.append((point1, point2))

    def try_postprocessing_passage(
        self,
        point1: Point,
        point2: Point,
    ) -> bool:
        """Safely open a passage during non-perfect post-processing."""
        if self.grid.is_open_passage(point1, point2):
            return False
        if not can_open_without_large_area(self.grid, point1, point2):
            return False
        was_open = self.grid.is_open_passage(point1, point2)
        if self.grid.open_passage(point1, point2) and not was_open:
            if self.generation_steps is not None:
                self.generation_steps.append((point1, point2))
            return True
        return False

    def get_unvisited_neighbors(self, point: Point) -> list[Point]:
        """Return unvisited playable neighbors of ``point``."""
        return [
            neighbor
            for neighbor in self.grid.get_playable_neighbors(point)
            if neighbor not in self.visited
        ]

    def generate(self) -> None:
        """Generate and optionally post-process the maze."""
        if not self.grid.is_playable(self.grid.start):
            raise ValueError("Entry cell must be playable")

        self.visited.add(self.grid.start)
        frontier = [
            (self.grid.start, neighbor)
            for neighbor in self.get_unvisited_neighbors(self.grid.start)
        ]

        while frontier:
            index = self.rng.randrange(len(frontier))
            current, neighbor = frontier[index]
            frontier[index] = frontier[-1]
            frontier.pop()

            if neighbor in self.visited:
                continue

            self.open_passage(current, neighbor)
            self.visited.add(neighbor)
            frontier.extend(
                (neighbor, candidate)
                for candidate in self.get_unvisited_neighbors(neighbor)
            )

        if len(self.visited) != self.grid.playable_cell_count:
            raise ValueError("Playable maze cells are disconnected")

        if not self.grid.perfect:
            PostProcessor(
                self.grid,
                self.rng,
                self.try_postprocessing_passage,
            ).process()


MazeGenerator = PrimGenerator
