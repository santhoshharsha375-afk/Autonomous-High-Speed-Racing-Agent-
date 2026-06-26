from typing import Tuple, Set, Dict


class HMMTracker:
    def __init__(self, track_width: int, track_height: int):
        self.width = track_width
        self.height = track_height

    def predict_next_states(self, current_opponents: Set[Tuple[int, int]]) -> Dict[Tuple[int, int], float]:

        belief_state = {}


        if not current_opponents:
            return belief_state

        jump_radius = [-2, -1, 0, 1, 2]
        prob_per_jump = 1.0 / (len(jump_radius) * len(jump_radius))

        for ox, oy in current_opponents:
            for dx in jump_radius:
                for dy in jump_radius:
                    nx, ny = ox + dx, oy + dy
                    if 0 <= nx < self.width and 0 <= ny < self.height:
                        if (nx, ny) not in belief_state:
                            belief_state[(nx, ny)] = 0.0

                        belief_state[(nx, ny)] += prob_per_jump

        return belief_state