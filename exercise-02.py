import tkinter as tk
import random

#program window
root = tk.Tk()
root.title("Alexa Joke Teller")
root.geometry("500x300")
root.config(bg="white")

#font size for text content
title_font = ("Arial", 16, "bold")
text_font = ("Arial", 12)

#takes a joke from the .txt file
jokes = []
try:
    with open("exercise-02.txt", "r") as f:
        for line in f:
            line = line.strip()
            if "|" in line:
                setup, punch = line.split("|", 1)
                jokes.append((setup, punch))
except:
    jokes = [("File error", "Could not read exercise-02.txt")]

#title label
joke_prompt = tk.Label(root, text='Alexa tell me a joke',
                  font=title_font, bg="white", fg="black")
joke_prompt.pack(pady=20)

#label for showing the joke text
joke_label = tk.Label(root, text="", font=text_font, bg="white",
                      fg="black", wraplength=450, justify="center")
joke_label.pack(pady=10)

#variable to hold the current joke instead of directly displaying it
joke_label.current = None

#function for selecting the punchline
def tell_joke():
    all_jokes = jokes
    chosen_joke = random.choice(all_jokes)
    joke_label.current = chosen_joke
    setup_text = chosen_joke[0]
    joke_label.config(text=setup_text)
    btn_tell.config(text="Tell me", command=show_punchline)

#function to display the punchline
def show_punchline():
    if joke_label.current is not None:
        setup, punch = joke_label.current
        full_text = setup + "\n\n" + punch
        joke_label.config(text=full_text)
        btn_tell.config(text="Tell me another joke", command=tell_joke)
    else:
        joke_label.config(text="No joke to tell yet. Click 'Tell me a joke' first.")


#button fo prompting the user to tell the program to tell a joke
btn_tell = tk.Button(root, text="Tell me a joke", font=text_font,
                     bg="lightgray", width=20, command=tell_joke)
btn_tell.pack(pady=10)

#function to quit the program
def quit_app():
    root.destroy()

#button for quitting the app
btn_exit = tk.Button(root, text="Quit", font=text_font,
                     bg="lightgray", width=20, command=quit_app)
btn_exit.pack(pady=5)
    
#runs the program
root.mainloop()
