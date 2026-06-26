import heapq
from typing import List, Tuple, Dict, Optional, Set
from models import State, RaceTrack


class PriorityQueue:
    def __init__(self):
        self.elements: List[Tuple[float, int, State]] = []
        self.counter = 0

    def is_empty(self) -> bool:
        return not self.elements

    def put(self, item: State, priority: float):
        heapq.heappush(self.elements, (priority, self.counter, item))
        self.counter += 1

    def get(self) -> State:
        return heapq.heappop(self.elements)[2]


class FastAgentPlanner:
    def __init__(self, track: RaceTrack):
        self.track = track

    def _heuristic(self, pos: Tuple[int, int]) -> float:
        min_dist = float('inf')
        for f_pos in self.track.finish_line:
            dist = abs(pos[0] - f_pos[0]) + abs(pos[1] - f_pos[1])
            if dist < min_dist:
                min_dist = dist
        return float(min_dist)

    def get_successors(self, state: State, opponent_positions: Set[Tuple[int, int]]) -> List[Tuple[State, float]]:
        successors = []
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)]
        for dx, dy in directions:
            nx, ny = state.position[0] + dx, state.position[1] + dy
            if 0 <= nx < self.track.width and 0 <= ny < self.track.height:

                if (nx, ny) not in self.track.walls and (nx, ny) not in opponent_positions:
                    next_state = State(position=(nx, ny), velocity=2)
                    successors.append((next_state, 1.0))
        return successors

    def plan_fast_step(self, start_pos: Tuple[int, int], opponent_positions: Set[Tuple[int, int]]) -> Tuple[int, int]:
        start_state = State(position=start_pos, velocity=2)
        frontier = PriorityQueue()
        frontier.put(start_state, 0.0)
        came_from: Dict[State, Optional[State]] = {start_state: None}
        cost_so_far: Dict[State, float] = {start_state: 0.0}
        found_finish: Optional[State] = None

        while not frontier.is_empty():
            current = frontier.get()

            if current.position in self.track.finish_line:
                found_finish = current
                break


            for next_state, action_cost in self.get_successors(current, opponent_positions):
                new_cost = cost_so_far[current] + action_cost
                priority = new_cost + self._heuristic(next_state.position)

                if next_state not in cost_so_far or new_cost < cost_so_far[next_state]:
                    cost_so_far[next_state] = new_cost
                    frontier.put(next_state, priority)
                    came_from[next_state] = current

        if found_finish is None:
            return start_pos

        path = []
        curr: Optional[State] = found_finish
        while curr is not None:
            path.append(curr.position)
            curr = came_from[curr]
        path.reverse()

        if len(path) > 1:
            return path[1]

        return start_pos