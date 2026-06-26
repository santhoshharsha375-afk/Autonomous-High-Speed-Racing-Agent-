from typing import Tuple, Set, Dict, List
from models import RaceTrack


class ExpectimaxDecisionMaker:
    def __init__(self, track: RaceTrack, max_depth: int = 1):
        self.track = track
        self.max_depth = max_depth

    def _expected_utility(self, pos: Tuple[int, int], opp_beliefs: Dict[Tuple[int, int], float]) -> float:
        min_dist_to_goal = min(
            abs(pos[0] - fx) + abs(pos[1] - fy)
            for fx, fy in self.track.finish_line
        )


        collision_probability = opp_beliefs.get(pos, 0.0)
        expected_collision_cost = collision_probability * 50

        return -min_dist_to_goal - expected_collision_cost

    def _get_legal_moves(self, pos: Tuple[int, int]) -> List[Tuple[int, int]]:
        moves = [pos]
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)]
        for dx, dy in directions:
            nx, ny = pos[0] + dx, pos[1] + dy
            if 0 <= nx < self.track.width and 0 <= ny < self.track.height:
                if (nx, ny) not in self.track.walls:
                    moves.append((nx, ny))
        return moves

    def get_best_tactical_move(self, agent_pos: Tuple[int, int], opp_beliefs: Dict[Tuple[int, int], float]) -> Tuple[
        int, int]:
        best_val = float('-inf')
        best_move = agent_pos

        for move in self._get_legal_moves(agent_pos):
            u = self._expected_utility(move, opp_beliefs)
            if u > best_val:
                best_val = u
                best_move = move

        return best_move