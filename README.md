# VAMO QUEBRAR TUDO E DEPOIS DAR PR

# ⚽ FM Tactic Advisor

A Python/Tkinter application that recommends a tactical approach based on
the team's strengths, tactical preferences and match objectives.

## 📸 Demo

![FM Tactic Advisor Demo](assets/demo.gif)

## 🎯 About the Project

FM Tactic Advisor is a tactical recommendation tool inspired by
football management games.

The user selects:

- Tactical style
- Team objective
- Defense rating ⭐
- Midfield rating ⭐
- Attack rating ⭐

Based on these inputs, the application calculates which tactical approach
best fits the selected objective and the team's strengths.

## 🧠 How It Works

The application uses a weighted scoring system.

Each tactical style has different weights for:

- Defense
- Midfield
- Attack

The selected objective also affects the final score of each tactic.

The tactic with the highest final score is recommended to the user.

In case of a tie, the application considers the user's selected tactical
preference as a tie-breaker.

## 🛠️ Technologies

- Python
- Tkinter

## 📚 What I Practiced

This project helped me practice:

- Object-oriented programming
- Tkinter GUI development
- `Frame`, `Label`, `Button` and `Radiobutton`
- `StringVar` and `IntVar`
- Event-driven programming
- Functions and callbacks
- Lists and dictionaries
- Loops and comprehensions
- Sorting and custom `lambda` functions
- Conditional logic
- Separating GUI logic from application logic

## 🚀 Running the Project

Clone the repository:

```bash
git clone https://github.com/totheabyss/fm-tactic-advisor.git
```
Navigate to the project directory:
```bash
cd fm-tactic-advisor
```
Run the application:
```bash
python main.py
```
No external libraries are required. The project uses Python's built-in
Tkinter library.

## 🔮 Possible Improvements

Some ideas for future versions:

- Add more tactical styles
- Add more detailed tactical recommendations
- Improve the visual design
- Add player-specific ratings
- Add more detailed explanations for each recommendation

## 👨‍💻 Author

Augusto Magalhães

This project was developed as part of my journey learning Python and
building projects for my developer portfolio.