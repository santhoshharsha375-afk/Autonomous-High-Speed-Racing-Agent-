import tkinter as tk
import random
from typing import Set, Tuple
from models import RaceTrack
from agent import UltimateHybridAgent


class RacingGUI:
    def __init__(self, track: RaceTrack, agent: UltimateHybridAgent):
        self.track = track
        self.agent = agent
        self.steps = 0
        self.cell_size = 70
        self.opponent_positions: Set[Tuple[int, int]] = set()

        self.root = tk.Tk()

        self.root.title("Racing Car Simulation")
        self.root.configure(bg="#0D1117")

        self.canvas = tk.Canvas(self.root, width=self.track.width * self.cell_size,
                                height=self.track.height * self.cell_size, bg="#161B22")
        self.canvas.pack(padx=20, pady=10)

        self.log_label = tk.Label(self.root, text="System Boot...", font=("Consolas", 10), fg="#00FF66", bg="#0D1117")
        self.log_label.pack(pady=5)

        self.update_opponents()
        self.draw_track()
        self.root.after(800, self.update_simulation)

    def update_opponents(self):
        self.opponent_positions.clear()
        cx, cy = self.agent.position
        while len(self.opponent_positions) < 3:
            dx, dy = random.choice([-2, -1, 1, 2]), random.choice([-2, -1, 1, 2])
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < self.track.width and 0 <= ny < self.track.height:
                if (nx, ny) not in self.track.walls and (nx, ny) not in self.track.finish_line:
                    self.opponent_positions.add((nx, ny))

    def draw_track(self):
        self.canvas.delete("all")
        for x in range(self.track.width):
            for y in range(self.track.height):
                x1, y1 = x * self.cell_size, y * self.cell_size
                x2, y2 = x1 + self.cell_size, y1 + self.cell_size

                if (x, y) in self.track.walls:
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill="#21262D")
                elif (x, y) in self.track.finish_line:
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill="#00FF66", outline="#00FF66")
                elif (x, y) in self.opponent_positions:
                    self.canvas.create_rectangle(x1 + 10, y1 + 10, x2 - 10, y2 - 10, fill="#FF0055")
                else:
                    self.canvas.create_rectangle(x1, y1, x2, y2, outline="#21262D")

        ax, ay = self.agent.position[0] * self.cell_size, self.agent.position[1] * self.cell_size
        self.canvas.create_rectangle(ax + 10, ay + 10, ax + self.cell_size - 10, ay + self.cell_size - 10,
                                     fill="#00F0FF")

    def update_simulation(self):
        if self.agent.position not in self.track.finish_line and self.steps < 40:
            next_pos, vel, trace = self.agent.calculate_move(self.opponent_positions)
            self.agent.position = next_pos
            self.update_opponents()
            self.steps += 1

            self.log_label.config(text=f"T{self.steps} | {trace}")
            self.draw_track()
            self.root.after(800, self.update_simulation)
        else:
            self.log_label.config(text=f"RACE FINISHED in {self.steps} steps.")

    def run(self):
        self.root.mainloop()