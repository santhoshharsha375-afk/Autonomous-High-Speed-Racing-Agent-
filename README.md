# 🏎️ Autonomous High-Speed Racing Agent

A Python-based autonomous racing simulation that combines Artificial Intelligence techniques such as **A\* Search**, **Expectimax**, **Constraint Satisfaction Problems (CSP)**, and **Hidden Markov Models (HMM)** to navigate a racing environment while avoiding obstacles and dynamic opponents.

---

# 📖 Overview

The **Autonomous High-Speed Racing Agent** is an AI-powered racing simulation built using Python and Tkinter.

The project demonstrates how multiple Artificial Intelligence techniques can work together to solve navigation and decision-making problems in a dynamic environment. The autonomous agent plans an optimal path, predicts possible opponent movements, evaluates risky situations, and makes safe driving decisions while moving toward the finish line.

---

# 📑 Table of Contents

- Overview
- Features
- AI Techniques Used
- Technologies Used
- Project Structure
- Working Process
- Installation
- Future Improvements
- Author

---

# 🚀 Features

- Autonomous racing agent simulation
- Dynamic obstacle avoidance
- Intelligent path planning
- Opponent movement prediction
- Tactical decision making
- Interactive graphical interface using Tkinter
- Random obstacle generation
- Finish line detection
- Real-time simulation updates

---

# 🤖 AI Techniques Used

### A* Search

Used for finding an efficient path from the starting position to the finish line while avoiding obstacles.

### Expectimax

Used to evaluate tactical moves when uncertainty exists due to moving opponents.

### Hidden Markov Model (HMM)

Predicts possible future locations of opponent vehicles based on their current positions.

### Constraint Satisfaction Problem (CSP)

Validates movement decisions by checking constraints before executing a move.

---

# 💻 Technologies Used

- Python
- Tkinter
- Object-Oriented Programming (OOP)
- Artificial Intelligence Concepts

---

# 📂 Project Structure

```
Autonomous-High-Speed-Racing-Agent

├── main.py
├── agent.py
├── planner.py
├── adversarial.py
├── probability.py
├── csp.py
├── gui.py
├── models.py
└── README.md
```

---

# ⚙️ Working Process

1. Generate a racing track with randomly placed obstacles.
2. Initialize the autonomous racing agent.
3. Predict possible opponent movements using HMM.
4. Compute the next movement using the A* planner.
5. Evaluate tactical alternatives using Expectimax.
6. Validate the selected move using CSP.
7. Update the simulation through the graphical interface.
8. Continue until the finish line is reached.

---

# ▶️ Installation

Clone the repository

```bash
git clone https://github.com/santhoshharsha375-afk/Autonomous-High-Speed-Racing-Agent-.git
```

Navigate to the project directory

```bash
cd Autonomous-High-Speed-Racing-Agent-
```

Run the application

```bash
python main.py
```

---

# 🚀 Future Improvements

- Reinforcement Learning based racing agent
- Improved opponent behaviour
- Multiple racing vehicles
- Different racing tracks
- Adjustable difficulty levels
- Performance statistics dashboard
- Enhanced graphical interface

---

# 👨‍💻 Author

**Y.H.N.V. Santhosh**

B.Tech – Computer Science & Information Technology

KL University

📧 Email: santhoshharsha375@gmail.com
