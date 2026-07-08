# 🐍 Snake Game - Pygame

A classic Snake Game developed using **Python** and **Pygame**. Control the snake, eat food, increase your score, grow longer, and try to beat your high score without crashing into the walls or yourself!

## 🎮 Game Preview

![Snake Game Preview](snake/game_preview.png)

## ✨ Features

- 🎮 Classic Snake Game mechanics
- 🏠 Custom welcome screen
- 💀 Custom Game Over screen
- 🏆 High score system
- 💾 High score automatically saved in a text file
- 🎵 Background music
- 🔊 Eating and death sound effects
- 🍎 Different types of food
- 📈 Snake grows after eating food
- ⌨️ Arrow Keys and WASD controls
- 🔄 Replay option after Game Over
- 🤫 Secret cheat code

## 🕹️ Controls

| Key | Action |
|-----|--------|
| `↑` or `W` | Move Up |
| `↓` or `S` | Move Down |
| `←` or `A` | Move Left |
| `→` or `D` | Move Right |
| `Enter` | Start / Replay Game |
| `Z` | 🤫 Secret Cheat: Add 20 Points |

## 🍎 Scoring System

- 🔴 Red Food → **+10 Points**
- 🟢 Green Food → **+20 Points**
- 🤫 Press `Z` → **+20 Points**
- 🏆 The high score is automatically saved in `highscore.txt`

## 🤫 Secret Cheat Code

Want some free points?

Press:

```text
Z
```

during the game to instantly add **20 points** to your score.

> Use it wisely! 😄

## 🛠️ Technologies Used

- Python
- Pygame
- Random Module
- OS Module

## 📁 Project Structure

```text
Snake-Game-Pygame/
│
├── snake/
│   ├── pygame_2_snake.py
│   ├── background.png
│   ├── game_background.png
│   ├── end_game.png
│   ├── bgm.mp3
│   ├── eating.mp3
│   ├── death.mp3
│   ├── highscore.txt
│   └── game_preview.png
│
├── .gitignore
└── README.md
```

## 🚀 How to Run the Game

### 1. Clone the Repository

```bash
git clone https://github.com/AnshulCodes3096/Snake-Game-Pygame.git
```

### 2. Open the Project Folder

```bash
cd Snake-Game-Pygame/snake
```

### 3. Install Pygame

Make sure Python is installed on your computer, then install Pygame:

```bash
pip install pygame
```

### 4. Run the Game

```bash
python pygame_2_snake.py
```

## 🎯 How to Play

Use the **Arrow Keys** or **WASD keys** to control the snake.

Eat food to increase your score and grow the snake.

Avoid colliding with the walls or the snake's own body and try to beat your previous high score!

And if things get difficult... remember the secret `Z` key. 🤫

## 🏆 High Score System

The game stores the highest score in the `highscore.txt` file.

If the player beats the previous high score, the new high score is automatically saved and displayed in future games.

## 🔊 Game Assets

The game includes:

- Custom welcome screen
- Custom game background
- Custom Game Over screen
- Background music
- Eating sound effect
- Death sound effect

These assets make the gameplay experience more interactive and enjoyable.

## 👨‍💻 Author

Developed by **Anshul Goyal**

## ⭐ Support

If you enjoyed the game, consider giving this repository a ⭐!
