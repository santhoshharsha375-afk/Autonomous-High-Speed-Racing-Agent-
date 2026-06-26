from dataclasses import dataclass, field
from typing import List, Tuple, Dict, Set, Optional

@dataclass(frozen=True)
class State:
    position: Tuple[int, int]
    velocity: int

    def __lt__(self, other: "State") -> bool:
        if self.position != other.position:
            return self.position < other.position
        return self.velocity < other.velocity

@dataclass
class RaceTrack:
    width: int
    height: int
    walls: Set[Tuple[int, int]]
    finish_line: Set[Tuple[int, int]]