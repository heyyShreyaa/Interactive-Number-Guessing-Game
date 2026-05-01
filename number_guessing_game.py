import tkinter as tk
import random

# --- Colors ---
BG_COLOR = "#1e1e2f"
BTN_COLOR = "#ff4b5c"
TEXT_COLOR = "#ffffff"
ACCENT = "#00ffcc"

# --- Messages ---
def get_message(category):
    messages = {
        "very_close_low": [
            "You’re extremely close — just a little higher.",
            "Almost there! Try a slightly higher number.",
            "Great attempt — just missed it by a small margin."
        ],
        "close_low": [
           "You’re on the right track — try a higher number.",
            "Good guess! Move slightly upwards.",
            "Close enough — adjust your guess upwards."
        ],
        "far_low": [
            "That’s quite far off — try a higher number.",
            "Not quite there — consider a larger number.",
            "You may want to increase your guess significantly."
        ],
        "very_close_high": [
            "Very close — try a slightly lower number.",
            "Almost perfect — just a bit lower.",
            "Great guess — reduce it slightly."
        ],
        "close_high": [
            "You’re close — try a slightly lower value.",
            "Good attempt — bring it down a little.",
            "Close enough — adjust downwards."
        ],
        "far_high": [
             "That’s quite high — try a lower number.",
            "Not quite there — consider a smaller value.",
            "You may want to decrease your guess significantly."
        ],
        "correct": [
            "Congratulations! That’s the correct number.",
            "Well done — you’ve guessed it right.",
            "Excellent! You found the correct answer."
        ]
    }
    return random.choice(messages[category])



# --- Game ---
number = random.randint(1, 100)
attempts = 0
max_attempts = 7


def set_difficulty():
    global max_attempts
    level = difficulty_var.get()
    if level == "Easy":
        max_attempts = 10
    elif level == "Medium":
        max_attempts = 7
    else:
        max_attempts = 5


def check_guess():
    global attempts, number

    try:
        guess = int(entry.get())
    except:
        result_label.config(text="⚠️ Abey padhe likhe gawaar, number daal😭", fg="red")
        return

    attempts += 1
    diff = abs(number - guess)

    if guess < number:
        msg = get_message("very_close_low") if diff <= 2 else get_message("close_low") if diff <= 10 else get_message("far_low")
    elif guess > number:
        msg = get_message("very_close_high") if diff <= 2 else get_message("close_high") if diff <= 10 else get_message("far_high")
    else:
        msg = get_message("correct")
        result_label.config(text=msg + f"\nAttempts: {attempts}", fg="#00ff00")
        return

    result_label.config(text=msg + f"\nAttempts: {attempts}/{max_attempts}", fg=ACCENT)

    if attempts >= max_attempts:
        result_label.config(text=f"😢 Game Over! Number tha {number}", fg="red")


def reset_game():
    global number, attempts
    set_difficulty()
    number = random.randint(1, 100)
    attempts = 0
    result_label.config(text="Game restarted 😎", fg=ACCENT)
    entry.delete(0, tk.END)


# --- GUI ---
root = tk.Tk()
root.title("NUMBER GUESSING GAME")
root.geometry("420x380")
root.configure(bg=BG_COLOR)

title = tk.Label(root, text="🎯 Guess Number (1-100)", font=("Arial", 18, "bold"),
                 bg=BG_COLOR, fg=TEXT_COLOR)
title.pack(pady=15)

difficulty_var = tk.StringVar(value="Medium")
difficulty_menu = tk.OptionMenu(root, difficulty_var, "Easy", "Medium", "Hard")
difficulty_menu.config(bg=BTN_COLOR, fg="white", font=("Arial", 10, "bold"))
difficulty_menu.pack(pady=5)

entry = tk.Entry(root, font=("Arial", 14), justify="center",
                 bg="#2c2c3e", fg="white", insertbackground="white")
entry.pack(pady=10)

guess_btn = tk.Button(root, text="Guess 🚀", command=check_guess,
                      bg=BTN_COLOR, fg="white", font=("Arial", 12, "bold"))
guess_btn.pack(pady=5)

result_label = tk.Label(root, text="", wraplength=320,
                        font=("Arial", 12),
                        bg=BG_COLOR, fg=ACCENT)
result_label.pack(pady=15)

reset_btn = tk.Button(root, text="Restart 🔄", command=reset_game,
                      bg="#ffaa00", fg="black", font=("Arial", 11, "bold"))
reset_btn.pack(pady=5)

root.mainloop()
