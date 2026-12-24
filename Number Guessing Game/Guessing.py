import tkinter as tk
import random

# Window setup
window = tk.Tk()
window.title("Number Guessing Game")
window.geometry("450x400")
window.resizable(False, False)

# Game variables
secret_number = random.randint(1, 100)
attempts = 0
max_attempts = 10


# Check user's guess
def check_guess():
    global attempts

    guess = guess_entry.get().strip()

    # Check empty or invalid input
    if not guess.isdigit():
        result_label.config(
            text="Please enter a valid number!",
            fg="red"
        )
        return

    guess = int(guess)

    # Check number range
    if guess < 1 or guess > 100:
        result_label.config(
            text="Enter a number between 1 and 100!",
            fg="red"
        )
        return

    attempts += 1

    attempts_label.config(
        text=f"Attempts: {attempts}/{max_attempts}"
    )

    # Check guess
    if guess == secret_number:
        result_label.config(
            text=f"Congratulations! You won in {attempts} attempts!",
            fg="green"
        )

        guess_button.config(state="disabled")
        guess_entry.config(state="disabled")
        return

    elif guess < secret_number:
        result_label.config(
            text="Too Low! Try a higher number.",
            fg="orange"
        )

    else:
        result_label.config(
            text="Too High! Try a lower number.",
            fg="orange"
        )

    # Check remaining attempts
    if attempts >= max_attempts:
        result_label.config(
            text=f"Game Over! The number was {secret_number}",
            fg="red"
        )

        guess_button.config(state="disabled")
        guess_entry.config(state="disabled")

    else:
        guess_entry.delete(0, tk.END)


# Restart game
def play_again():
    global secret_number, attempts

    secret_number = random.randint(1, 100)
    attempts = 0

    guess_entry.config(state="normal")
    guess_entry.delete(0, tk.END)

    guess_button.config(state="normal")

    result_label.config(
        text="New Game Started! Make your guess.",
        fg="blue"
    )

    attempts_label.config(
        text=f"Attempts: {attempts}/{max_attempts}"
    )

    guess_entry.focus_set()


# Heading
title_label = tk.Label(
    window,
    text="NUMBER GUESSING GAME",
    font=("Arial", 20, "bold")
)

title_label.pack(pady=20)


# Instructions
label = tk.Label(
    window,
    text="Guess a number between 1 and 100",
    font=("Arial", 14)
)

label.pack(pady=10)


# Input box
guess_entry = tk.Entry(
    window,
    font=("Arial", 18),
    justify="center",
    width=15
)

guess_entry.pack(pady=10)


# Guess button
guess_button = tk.Button(
    window,
    text="Guess",
    font=("Arial", 16),
    width=12,
    command=check_guess
)

guess_button.pack(pady=13)


# Result label
result_label = tk.Label(
    window,
    text="Enter your first guess!",
    font=("Arial", 12)
)

result_label.pack(pady=10)


# Attempts counter
attempts_label = tk.Label(
    window,
    text=f"Attempts: {attempts}/{max_attempts}",
    font=("Arial", 12, "bold")
)

attempts_label.pack(pady=5)


# Play Again button
play_again_button = tk.Button(
    window,
    text="Play Again",
    font=("Arial", 14),
    width=12,
    command=play_again
)

play_again_button.pack(pady=10)


# Press Enter to submit guess { hanles the events done by mouse }
window.bind("<Return>", lambda event: (
    check_guess() if guess_button["state"] == "normal" else None
))

# Start the application
window.mainloop()
