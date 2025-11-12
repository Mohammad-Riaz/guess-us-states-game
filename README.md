# 🗺️ Guess the US States Game

A fun and educational Python game where you guess all **50 US states** using the **Turtle graphics module** and **Pandas**!

When you correctly guess a state's name, it appears on the map.  
The goal is to name all 50 states — or type **"Exit"** anytime to quit and see which states you missed.

---

## 🎮 Features
- Interactive map using **Turtle Graphics**
- Data handling with **Pandas** and **CSV**
- Learn all US states while playing
- Displays correct guesses on the map
- Option to exit anytime and save missed states

---

## 🧠 How It Works
1. A blank US map appears on the screen.  
2. You type the name of a US state.  
3. If correct → The state name appears in its location.  
4. If incorrect → You can try again.  
5. Type `Exit` to quit and generate a CSV of missing states.

---

## 📁 Project Structure
guess-us-states-game/
- 50_states.csv # Contains all states with their x/y coordinates
- blank_states_img.gif # Map image used by Turtle
- main.py # Main game code
- state_writer.py # Class for writing state names on the map
- README.md # Project documentation


---

## ⚙️ Requirements
Make sure you have the following installed:
```bash
pip install pandas
Python version: 3.8 or higher
```

---

▶️ How to Run
```bash
python main.py
```

---

💡 Learning Concepts
Working with CSV files using Pandas

Using Turtle Graphics for visual output

Implementing OOP (Classes) in Python

Input handling and simple game logic

---

📜 License
This project is open-source and free to use.