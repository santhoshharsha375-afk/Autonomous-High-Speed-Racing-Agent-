import random
from models import RaceTrack
from agent import UltimateHybridAgent
from gui import RacingGUI


def run_simulation():
    width = 10
    height = 10
    walls = set()
    while len(walls) < 15:
        wx, wy = random.randint(0, width - 1), random.randint(0, height - 1)
        if wx > 1 or wy > 1:
            if (wx, wy) not in [(9, 9), (9, 8), (8, 9)]:
                walls.add((wx, wy))

    finish_line = {(9, 9), (9, 8), (8, 9)}
    track = RaceTrack(width=width, height=height, walls=walls, finish_line=finish_line)

    agent = UltimateHybridAgent((0, 0), track)
    gui = RacingGUI(track, agent)
    gui.run()


if __name__ == "__main__":
    run_simulation()