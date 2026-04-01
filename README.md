# 🐑 Farm Rescue

A grid-based game built with Python and Pygame where you must rescue your sheep before the wolf gets there!

## 🎮 Gameplay
- Navigate the **farmer** (yellow) to reach the **sheep** (white)
- Avoid the **wolf** (red) — it uses A* pathfinding to hunt the sheep
- Beat the 30-second timer to win!

## 🕹️ Controls
| Key | Action |
|-----|--------|
| Arrow Keys | Move farmer |
| H | Show hint path (A* route, -5 points) |
| R | Restart game |

## 📦 Installation

1. Clone the repository:
```bash
   git clone https://github.com/YOUR_USERNAME/farm-rescue.git
   cd farm-rescue
```

2. Install dependencies:
```bash
   pip install pygame
```

3. Run the game:
```bash
   python main.py
```

## 🧠 How It Works
- **A\* Algorithm** (`astar.py`) is used for both the wolf's pathfinding and the player hint system
- Obstacles are randomly generated each round
- Wolf moves every 7 ticks with a 70% chance of following the optimal path

## 📁 Project Structure
```
farm-rescue/
├── main.py      # Game logic, rendering, input handling
├── astar.py     # A* pathfinding algorithm
└── README.md    # This file
```

## 🏆 Scoring
- Each move costs **1 point**
- Using a hint costs **5 points**
- Rescuing the sheep earns **+100 points**
```

## 3. Create a `.gitignore`

Create a `.gitignore` file to keep your repo clean:
```
__pycache__/
*.pyc
*.pyo
.env
venv/
.DS_Store