# ⚽ FM Tactic Advisor

A Python/Tkinter application that recommends a tactical approach and formation based on the team's strengths, tactical preferences, match objectives and the position of the team's best player.

## 📸 Demo

![FM Tactic Advisor Demo](assets/demo.gif)

## 🎯 About the Project

FM Tactic Advisor is a tactical recommendation tool inspired by football management games.

The user selects:

- Tactical style
- Team objective
- Defense rating ⭐
- Midfield rating ⭐
- Attack rating ⭐
- Position of the team's best player

Based on these inputs, the application calculates which tactical approach and formation best fit the team's characteristics and selected objective.

The application also provides visual feedback through animated GIFs representing the selected tactical style and objective.

## 🧠 How It Works

The application uses a weighted scoring system.

Each tactical style has different weights for:

- Defense
- Midfield
- Attack

The selected objective also affects the final score of each tactic.

The tactic with the highest final score is recommended to the user.

In case of a tie, the application considers the user's selected tactical preference as a tie-breaker.

The application then evaluates available formations based on:

- The team's defensive, midfield and attacking ratings
- The position of the team's best player
- The positions available in each formation

The formation with the highest score is recommended alongside the tactical approach.

The recommended formation is then displayed visually on a football pitch.

## 🎬 Visual Feedback

The application uses animated GIFs to provide visual representations of the selected tactical style and match objective.

GIFs are loaded locally and displayed inside the Tkinter interface using Pillow.

The GIF player handles:

- Loading animated GIF frames
- Frame-by-frame animation
- Dynamic GIF changes
- Cancelling previous animations when switching GIFs

## ⚽ Tactical Formation Display

Recommended formations are represented visually on a football pitch.

Formations use predefined position slots, allowing the application to determine which positions are required for each formation.

The current position system includes:

- GK
- CB
- FB
- WB
- DM
- CM
- WM
- Winger
- CAM
- ST

This structure allows new formations and positions to be added without changing the core recommendation logic.

## 🛠️ Technologies

- Python
- Tkinter
- Pillow
- Object-oriented programming
- Git / GitHub

## 📚 What I Practiced

This project helped me practice:

- Object-oriented programming
- Tkinter GUI development
- `Frame`, `Label`, `Button`, `Radiobutton`, `Canvas` and `Combobox`
- `StringVar` and `IntVar`
- Event-driven programming
- Functions and callbacks
- Lists, dictionaries and sets
- Loops and comprehensions
- Sorting and custom `lambda` functions
- Conditional logic
- Weighted scoring systems
- Working with images and animated GIFs
- Pillow image processing
- Tkinter `after()` and `after_cancel()`
- Separating GUI logic from application logic
- Organizing data separately from application logic
- Git branching, merging and version control

## 🚀 Running the Project

Clone the repository:

```bash
git clone https://github.com/totheabyss/fm-tactic-advisor.git
````
Navigate to the project directory:
```bash
cd fm-tactic-advisor
```
Install the required dependency:
```bash
pip install Pillow
```
Run the application:
```bash
python main.py
```
## 🔮 Possible Improvements
Some ideas for future versions:
- Add more tactical styles
- Add more formations
- Improve formation evaluation
- Add player-specific attributes
- Add more detailed tactical recommendations
- Improve the visual design
- Add more detailed explanations for each recommendation
- Add more realistic player positioning and tactical roles

## 👨‍💻 Author

Augusto Magalhães

This project was developed as part of my journey learning Python and building projects for my developer portfolio.