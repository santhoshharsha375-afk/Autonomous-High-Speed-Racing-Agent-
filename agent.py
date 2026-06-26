from typing import Tuple, Dict, Set
from models import RaceTrack
from planner import FastAgentPlanner
from csp import ExplainableCSP
from adversarial import ExpectimaxDecisionMaker
from probability import HMMTracker


class UltimateHybridAgent:
    def __init__(self, start_pos: Tuple[int, int], track: RaceTrack):
        self.position = start_pos
        self.planner = FastAgentPlanner(track)
        self.expectimax = ExpectimaxDecisionMaker(track)
        self.hmm = HMMTracker(track.width, track.height)

    def calculate_move(self, opponent_positions: Set[Tuple[int, int]]) -> Tuple[Tuple[int, int], int, str]:


        belief_state = self.hmm.predict_next_states(opponent_positions)


        global_target = self.planner.plan_fast_step(self.position, opponent_positions)


        tactical_target = self.expectimax.get_best_tactical_move(self.position, belief_state)


        chosen_next_pos = global_target
        policy_log = "A* Path Clear."

        if global_target == self.position:
            chosen_next_pos = tactical_target
            policy_log = "A* BLOCKED: Expectimax searching for opening."
        elif belief_state.get(global_target, 0.0) > 0.20:
            chosen_next_pos = tactical_target
            policy_log = f"EXPECTIMAX OVERRIDE: Danger at {global_target}."


        csp_solver = ExplainableCSP(chosen_next_pos, opponent_positions)
        velocity, csp_explanation = csp_solver.solve_with_lcv()

        if velocity == 0:
            chosen_next_pos = self.position
            policy_log = csp_explanation

        trace = f"Target: {chosen_next_pos} | Vel: {velocity} | Reason: {policy_log}"
        return chosen_next_pos, velocity, trace