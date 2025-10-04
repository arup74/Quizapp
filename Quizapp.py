import tkinter as tk
from tkinter import ttk
import winsound  

# Quiz Data
questions = [
    ("What is the output of print(2 ** 3)?", ["6", "8", "9", "5"], "8"),
    ("Which keyword is used to define a function in Python?", ["def", "func", "function", "define"], "def"),
    ("What is the correct file extension for Python files?", [".pyt", ".pt", ".py", ".python"], ".py"),
    ("What data type is used to store True or False values?", ["int", "str", "bool", "float"], "bool")
]

current = 0
score = 0

def start_quiz():
    start_button.pack_forget()
    title_label.pack_forget()
    progress_bar.pack(pady=10)
    status_label.pack(pady=5)
    show_question()

def play_correct_sound():
    # "Beep" for correct answer
    winsound.Beep(1000, 200)  # frequency, duration in ms

def play_wrong_sound():
    # Lower pitch for wrong answer
    winsound.Beep(400, 300)

def check_answer(answer):
    global score
    correct_answer = questions[current][2]
    if answer == correct_answer:
        feedback_label.config(text="✅ Correct!", fg="green")
        play_correct_sound()
        score += 1
    else:
        feedback_label.config(text=f"❌ Wrong! Correct: {correct_answer}", fg="red")
        play_wrong_sound()

    feedback_label.pack()
    update_status()
    root.after(1500, next_question)

def next_question():
    feedback_label.pack_forget()
    global current
    current += 1
    if current < len(questions):
        show_question()
    else:
        show_result()

def show_question():
    question_label.config(text=questions[current][0])
    question_label.pack(pady=20)
    update_status()
    progress_bar['value'] = (current / len(questions)) * 100

    for i in range(4):
        buttons[i].config(
            text=questions[current][1][i],
            command=lambda ans=questions[current][1][i]: check_answer(ans)
        )
        buttons[i].pack(pady=8)

def update_status():
    status_label.config(text=f"Question {current + 1} of {len(questions)} | Score: {score}")

def show_result():
    progress_bar['value'] = 100
    question_label.config(text=f"🎉 Quiz Over!\nYou got {score} out of {len(questions)} correct.")
    status_label.config(text=f"Final Score: {score}/{len(questions)}")
    for btn in buttons:
        btn.pack_forget()
    feedback_label.pack_forget()
    restart_button.pack(pady=15)

def restart_quiz():
    global current, score
    current = 0
    score = 0
    restart_button.pack_forget()
    progress_bar['value'] = 0
    show_question()

# GUI setup
root = tk.Tk()
root.title("Quiz App")
root.geometry("450x400")
root.config(bg="#cce6ff")

title_label = tk.Label(root, text="🧠 Quiz App 🧠", font=("Arial", 18, "bold"), bg="#cce6ff", fg="#003366")
title_label.pack(pady=30)

question_label = tk.Label(root, text="", font=("Arial", 14), wraplength=350, bg="#cce6ff", fg="#003366")

feedback_label = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#cce6ff")

status_label = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#cce6ff", fg="#003366")

# Progress bar
progress_bar = ttk.Progressbar(root, orient="horizontal", length=300, mode="determinate")
progress_bar['maximum'] = 100

buttons = []
for _ in range(4):
    btn = tk.Button(
        root,
        text="",
        width=20,
        font=("Arial", 12, "bold"),
        bg="#3399ff",
        fg="white",
        activebackground="#0066cc",
        relief="raised",
        bd=3
    )
    buttons.append(btn)

start_button = tk.Button(
    root,
    text="Start Quiz",
    font=("Arial", 14, "bold"),
    bg="#0066cc",
    fg="white",
    activebackground="#004c99",
    width=15,
    command=start_quiz
)
start_button.pack(pady=30)

restart_button = tk.Button(
    root,
    text="Restart Quiz",
    font=("Arial", 14, "bold"),
    bg="#0066cc",
    fg="white",
    activebackground="#004c99",
    width=15,
    command=restart_quiz
)

root.mainloop()
