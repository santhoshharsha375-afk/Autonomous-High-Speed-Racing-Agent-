from typing import List, Tuple, Dict, Optional, Set


class ExplainableCSP:
    def __init__(self, proposed_pos: Tuple[int, int], opponent_positions: Set[Tuple[int, int]]):
        self.proposed_pos = proposed_pos
        self.opponent_positions = opponent_positions
        self.explanation_trace = "CSP OK."

    def is_consistent(self, velocity: int) -> bool:
        if self.proposed_pos in self.opponent_positions and velocity > 0:
            return False
        return True

    def solve_with_lcv(self) -> Tuple[int, str]:

        for test_v in [2, 0]:
            if self.is_consistent(test_v):
                if test_v == 0 and self.proposed_pos in self.opponent_positions:
                    self.explanation_trace = f"CONSTRAINT FAILED: Cell {self.proposed_pos} occupied. Braking enforced."
                return test_v, self.explanation_trace

        self.explanation_trace = "FATAL CONSTRAINT ERROR."
        return 0, self.explanation_trace