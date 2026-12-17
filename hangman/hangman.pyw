import tkinter as tk
from pathlib import Path
import subprocess
import sys
import listen
import random

word = []
visible = []
wrong_guesses = 0
word_window = None
root = tk.Tk()
root.iconbitmap("hangman_img/hangman_icon.ico")
root.config(bg="black")
root.title("Hangman")
root.geometry("1000x700")
image = tk.PhotoImage(file="hangman_img/hangman_start.png")
image = image.subsample(3, 3)
img_label = tk.Label(root, image=image, bg="black")
img_label.pack()

def random_word():
    global word
    word = [letter.upper() for letter in random.choice(listen.words)]
    text_aendern()
    mp_or_sp.destroy()
def word_window_open():
    global word_window
    global word_input
    def submit_word(event=None):
        global word
        word = [letter.upper() for letter in word_input.get()]
        text_aendern()
    mp_or_sp.destroy()
    word_window = tk.Toplevel(root)
    word_window.iconbitmap("hangman_img/hangman_icon.ico")
    word_window.transient(root)
    word_window.title("Word Input")
    word_window.geometry("400x250")
    word_window.config(bg="black")
    word_input = tk.Entry(word_window, bg="lightgray", fg="black", width=15, font=("Comic Sans MS", 30), validate="key", validatecommand=validate_command_word)
    word_input.pack(pady=20)
    word_window_text = tk.Label(word_window, text="Enter a word!\nCapitalization will be ignored.", font=("Arial", 20), bg="black", fg="white")
    word_window_text.pack()
    word_button = tk.Button(word_window, text="Submit", font=("Arial", 20), bg="black", fg="white", command=submit_word, relief = "raised", width=10, height=1, activebackground="gray")
    word_button.pack(pady=10)
    word_input.bind("<Return>", submit_word)
def play_again():
    script = Path(__file__).resolve()
    subprocess.Popen([sys.executable, script], cwd=script.parent)  
    root.destroy()
def color_normal():
    root.config(bg="black")
    img_label.config(bg="black")
    guess_button.config(bg="black")
    guess_input.config(bg="lightgray")
    guess_label.config(bg="black")
    text.config(bg="black")
def check_word_input(text_input):
    if len(text_input) <= 17 and text_input.isalpha() or text_input == "":
        return True
    return False
def text_aendern():
    global word, visible, image
    if word:
        visible = ["_"] * len(word)
        text.config(text=" ".join(visible))
        if word_window is not None and word_window.winfo_exists():
            word_window.destroy()
        image = tk.PhotoImage(file="hangman_img/hangman_0.png").subsample(3, 3)
        img_label.config(image=image)
def check_letter_input(text_input):
    global word
    if len(text_input) <= 1 and text_input.isalpha() or text_input == "":
        return True
    return False

def check_guess(guess):
    global wrong_guesses, image
    if not guess:
        return
    guess_input.delete(0, tk.END)
    if guess.upper() in word:
        for time, letter in enumerate(word):
            if letter == guess.upper():
                visible[time] = letter
                text.config(text=" ".join(visible))
                root.config(bg="green")
                img_label.config(bg="green")
                guess_button.config(bg="green")
                guess_input.config(bg="green")
                guess_label.config(bg="green")
                text.config(bg="green")
                root.config(bg="green")
                root.after(2000, color_normal)
        if "_" not in visible:
            end_window = tk.Toplevel(root)
            end_window.iconbitmap("hangman_img/hangman_icon.ico")
            end_window.transient(root)
            end_window.title("End of Game")
            end_window.geometry("400x270")
            end_window.config(bg="black")
            end_text = tk.Label(end_window, text=f"You won!", font=("Arial", 20), bg="black", fg="white")
            end_text.pack(pady=20)
            play_again_button = tk.Button(end_window, text="Play Again", font=("Arial", 20), bg="black", fg="white", relief = "raised", width=10, height=1, activebackground="gray", command=play_again)
            play_again_button.pack(pady=10)
            guess_button.config(state="disabled")
            guess_input.config(state="disabled")
            quit_button = tk.Button(end_window, text="Quit", font=("Arial", 20), bg="black", fg="white", relief = "raised", width=10, height=1, activebackground="gray", command=root.destroy)
            quit_button.pack(pady=10)
    else:
        wrong_guesses += 1
        if wrong_guesses > 13:
            end_window = tk.Toplevel(root)
            end_window.iconbitmap("hangman_img/hangman_icon.ico")
            end_window.transient(root)
            end_window.title("End of Game")
            end_window.geometry("400x270")
            end_window.config(bg="black")
            end_text = tk.Label(end_window, text=f"You lost!\nThe word was: {''.join(word)}", font=("Arial", 20), bg="black", fg="white")
            end_text.pack(pady=20)
            guess_button.config(state="disabled")
            guess_input.config(state="disabled")
            play_again_button = tk.Button(end_window, text="Play Again", font=("Arial", 20), bg="black", fg="white", relief = "raised", width=10, height=1, activebackground="gray", command=play_again)
            play_again_button.pack(pady=10)
            quit_button = tk.Button(end_window, text="Quit", font=("Arial", 20), bg="black", fg="white", relief = "raised", width=10, height=1, activebackground="gray", command=root.destroy)
            quit_button.pack(pady=10)
        image = image=tk.PhotoImage(file=f"hangman_img/hangman_{wrong_guesses}.png").subsample(3, 3)
        img_label.config(image=image)
        root.config(bg="red")
        img_label.config(bg="red")
        guess_button.config(bg="red")
        guess_input.config(bg="red")
        guess_label.config(bg="red")
        text.config(bg="red")
        root.after(2000, color_normal)

validate_command_word = (root.register(check_word_input), "%P")
validate_command_letter = (root.register(check_letter_input), "%P")
mp_or_sp = tk.Toplevel(root)
mp_or_sp.iconbitmap("hangman_img/hangman_icon.ico")
mp_or_sp.transient(root)
mp_or_sp.title("Multiplayer or Single Player")
mp_or_sp.geometry("400x270")
mp_or_sp.config(bg="black")
mp_or_sp_text = tk.Label(mp_or_sp, text="Random or self-choosen word?", font=("Arial", 20), bg="black", fg="white")
mp_or_sp_text.pack(pady=20)
sp_button = tk.Button(mp_or_sp, text="random word", font=("Arial", 20), bg="black", fg="white", relief = "raised", width=20, height=1, activebackground="gray", command=random_word)
sp_button.pack(pady=10)
mp_button = tk.Button(mp_or_sp, text="self-choosen word", font=("Arial", 20), bg="black", fg="white", relief = "raised", width=20, height=1, activebackground="gray", command=word_window_open)
mp_button.pack(pady=10)
text = tk.Label(root, text="", font=("Arial", 30), bg="black", fg="white")
text.pack()
guess_label = tk.Label(root, text="Guess a letter:", font=("Arial", 20), bg="black", fg="white")
guess_label.pack()
guess_input = tk.Entry(root, bg="lightgray", fg="black", width=2, font=("Comic Sans MS", 60), validate="key", validatecommand=validate_command_letter)
guess_input.pack(pady=20)
guess_button = tk.Button(root, text="Guess", font=("Arial", 20), bg="black", fg="white", relief = "raised", width=10, height=1, activebackground="gray", command = lambda: check_guess(guess_input.get()))
guess_button.pack(pady=10)
guess_input.bind("<Return>", lambda event: check_guess(guess_input.get()))

root.mainloop()