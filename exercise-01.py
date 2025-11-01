import tkinter as tk  # tool used to add aesthetics
import random  # for random integers
from tkinter import messagebox  # for feedback

#global variables
level = 0
q_number = 0
score = 0
num1 = 0
num2 = 0
op = ""
correct = 0
first_try = True

#main window setup
root = tk.Tk()
root.title("Arithmetic Quiz Game")
root.geometry("400x300")
root.config(bg="white")

#fonts
title_font = ("Arial", 16, "bold")
text_font = ("Arial", 12)
small_font = ("Arial", 10)

#generates random integers in a systemized manner
def randomInt(level):
    if level == 1:
        return random.randint(1, 9)
    elif level == 2:
        return random.randint(10, 99)
    elif level == 3:
        return random.randint(1000, 9999)
    else:
        return 0

#creates random expressions for each quiz round
def decideOperation():
    return random.choice(['+', '-'])

#enables the program to calculate the given expression correctly
def calculateAnswer(num1, num2, operator):
    if operator == '+':
        return num1 + num2
    else:
        return num1 - num2

#declares the mark depending on quiz score
def getGrade(score):
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"

#clears the screen
def clearWindow():
    for w in root.winfo_children():
        w.destroy()

#level selection functions
def easyLevel():
    startQuiz(1)

def mediumLevel():
    startQuiz(2)

def hardLevel():
    startQuiz(3)

#first screen
def menuScreen():
    clearWindow()
    title = tk.Label(root, text="Select Difficulty Level", font=title_font, bg="white", fg="black")
    title.pack(pady=20)

    btn_easy = tk.Button(root, text="1. Easy", command=easyLevel, bg="lightgray", width=20)
    btn_easy.pack(pady=5)

    btn_medium = tk.Button(root, text="2. Moderate", command=mediumLevel, bg="lightgray", width=20)
    btn_medium.pack(pady=5)

    btn_hard = tk.Button(root, text="3. Advanced", command=hardLevel, bg="lightgray", width=20)
    btn_hard.pack(pady=5)

#starts quiz
def startQuiz(lvl):
    global level, q_number, score, first_try
    level = lvl
    q_number = 0
    score = 0
    first_try = True
    nextQuestion()

#goes to next question
def nextQuestion():
    global q_number, num1, num2, op, correct, first_try

    if q_number == 10:
        showResult()
        return

    clearWindow()
    first_try = True
    q_number += 1

    num1 = randomInt(level)
    num2 = randomInt(level)
    op = decideOperation()
    correct = calculateAnswer(num1, num2, op)

    lbl_q = tk.Label(root, text=f"Question {q_number}/10", font=small_font, bg="white", fg="gray40")
    lbl_q.pack(pady=(10, 0))

    lbl_problem = tk.Label(root, text=f"{num1} {op} {num2} = ?", font=title_font, bg="white")
    lbl_problem.pack(pady=10)

    global entry, lbl_feedback
    entry = tk.Entry(root, font=text_font, width=10, justify="center")
    entry.pack(pady=5)
    entry.focus()

    lbl_feedback = tk.Label(root, text="", font=small_font, bg="white")
    lbl_feedback.pack(pady=5)

    btn_submit = tk.Button(root, text="Submit", command=checkAnswer, bg="lightgray", width=10)
    btn_submit.pack(pady=10)

#checks the answer
def checkAnswer():
    global score, first_try

    answer_text = entry.get()

    if not answer_text.strip().isdigit() and not (answer_text.startswith('-') and answer_text[1:].isdigit()):
        lbl_feedback.config(text="Enter a valid number!", fg="red")
        return

    user_ans = int(answer_text)

    if user_ans == correct:
        if first_try:
            score += 10
        else:
            score += 5
        lbl_feedback.config(text="Correct!", fg="green")
        root.after(800, nextQuestion)
    else:
        if first_try:
            first_try = False
            lbl_feedback.config(text="Wrong! Try again.", fg="red")
            entry.delete(0, tk.END)
        else:
            lbl_feedback.config(text=f"Wrong again! Answer: {correct}", fg="red")
            root.after(1000, nextQuestion)

#final screen
def showResult():
    clearWindow()
    grade = getGrade(score)

    lbl_end = tk.Label(root, text="Quiz Complete!", font=title_font, bg="white", fg="black")
    lbl_end.pack(pady=20)

    lbl_score = tk.Label(root, text=f"Score: {score}/100", font=text_font, bg="white")
    lbl_score.pack(pady=5)

    lbl_grade = tk.Label(root, text=f"Grade: {grade}", font=text_font, bg="white")
    lbl_grade.pack(pady=5)

    btn_play = tk.Button(root, text="Play Again", command=menuScreen, bg="lightgray", width=15)
    btn_play.pack(pady=10)

    btn_exit = tk.Button(root, text="Exit", command=root.destroy, bg="lightgray", width=15)
    btn_exit.pack(pady=5)

#run the game
menuScreen()
root.mainloop()
