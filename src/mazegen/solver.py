"""Breadth-first shortest-path solver for generated mazes."""

from collections import deque

from .maze_generator import Grid, Point


class BFS:
    """Solve a maze grid using breadth-first search."""

    def __init__(self, grid: Grid):
        """Initialize the solver for ``grid``."""
        self.grid = grid

    def get_accessible_neighbors(self, point: Point) -> list[Point]:
        """Return adjacent playable cells connected by an open passage."""
        return self.grid.get_open_playable_neighbors(point)

    def reconstruct_path(
            self, parent: dict[Point, Point | None]) -> list[Point]:
        """Reconstruct the path from ``grid.start`` to ``grid.end``."""
        path = [self.grid.end]
        current = self.grid.end
        while parent[current] is not None:
            following = parent[current]
            if following is None:
                break
            path.append(following)
            current = following
        path.reverse()
        return path

    def find_path(self) -> list[Point] | None:
        """Find a shortest path from entry to exit, or ``None`` if none."""
        if not self.grid.is_playable(
                self.grid.start) or not self.grid.is_playable(
                self.grid.end):
            return None

        visited = {self.grid.start}
        queue = deque([self.grid.start])
        parent: dict[Point, Point | None] = {self.grid.start: None}
        while queue:
            current = queue.popleft()
            if current == self.grid.end:
                return self.reconstruct_path(parent)
            for neighbor in self.get_accessible_neighbors(current):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
                    parent[neighbor] = current

        return None

    def get_direction(self, path: list[Point]) -> list[str]:
        """Convert a sequence of adjacent points into N/E/S/W steps."""
        result = []
        for current, following in zip(path, path[1:]):
            if current.x > following.x:
                result.append("W")
            elif current.x < following.x:
                result.append("E")
            elif current.y > following.y:
                result.append("N")
            elif current.y < following.y:
                result.append("S")

        return result
