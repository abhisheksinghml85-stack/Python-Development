# Rock Paper Scissors Game using Tkinter

import tkinter as tk
import random
from PIL import Image, ImageTk
from pathlib import Path


# Game choices
choices = ["rock", "paper", "scissors"]

# Score variables
wins = 0
losses = 0
draws = 0


# Main game logic
def play_game(player):
    global wins, losses, draws

    computer = random.choice(choices)

    if player == computer:
        result = "It's a Draw!"
        draws += 1
        color = "orange"

        # Both characters normal
        player_label.config(image=player_photo)
        computer_label.config(image=computer_photo)

    elif (
        (player == "rock" and computer == "scissors")
        or (player == "paper" and computer == "rock")
        or (player == "scissors" and computer == "paper")
    ):
        result = "You Win!"
        wins += 1
        color = "green"

        # Player winning image
        player_label.config(image=player_win_photo)
        computer_label.config(image=computer_photo)

    else:
        result = "Computer Wins!"
        losses += 1
        color = "red"

        # Computer winning image
        player_label.config(image=player_photo)
        computer_label.config(image=computer_win_photo)

    # Display choices
    choice_label.config(
        text=f"You chose: {player.capitalize()}\n"
             f"Computer chose: {computer.capitalize()}"
    )

    # Display result
    result_label.config(
        text=result,
        fg=color
    )

    # Update scoreboard
    score_label.config(
        text=f"Wins: {wins}    Losses: {losses}    Draws: {draws}"
    )


# Reset game
def reset_game():
    global wins, losses, draws

    wins = 0
    losses = 0
    draws = 0

    # Reset character images
    player_label.config(image=player_photo)
    computer_label.config(image=computer_photo)

    # Reset choices
    choice_label.config(
        text="Choose Rock, Paper or Scissors!"
    )

    # Reset result
    result_label.config(
        text="",
        fg="black"
    )

    # Reset scoreboard
    score_label.config(
        text="Wins: 0    Losses: 0    Draws: 0"
    )


# Create main window
window = tk.Tk()

window.title("Rock Paper Scissors")
window.geometry("650x650")
window.resizable(False, False)
window.configure(bg="#f0f4f8")


# Title
title_label = tk.Label(
    window,
    text="Rock Paper Scissors",
    font=("Arial", 22, "bold"),
    bg="#f0f4f8"
)
title_label.pack(pady=15)


# Image directory
image_dir = Path(__file__).resolve().parent


# Function to load images
def load_image(filename):
    img = Image.open(image_dir / filename)
    img = img.resize((150, 150))
    return ImageTk.PhotoImage(img)


# Load normal images
player_photo = load_image("player.png")
computer_photo = load_image("computer.png")

# Load winning images
player_win_photo = load_image("player_win.png")
computer_win_photo = load_image("computer_win.png")


# Character frame
character_frame = tk.Frame(
    window,
    bg="#f0f4f8"
)
character_frame.pack(pady=10)


# Player character
player_label = tk.Label(
    character_frame,
    image=player_photo,
    text="You",
    compound="top",
    font=("Arial", 14, "bold"),
    bg="#f0f4f8"
)
player_label.pack(side="left", padx=30)


# VS label
vs_label = tk.Label(
    character_frame,
    text="VS",
    font=("Arial", 22, "bold"),
    fg="red",
    bg="#f0f4f8"
)
vs_label.pack(side="left", padx=15)


# Computer character
computer_label = tk.Label(
    character_frame,
    image=computer_photo,
    text="Computer",
    compound="top",
    font=("Arial", 14, "bold"),
    bg="#f0f4f8"
)
computer_label.pack(side="left", padx=30)


# Instructions
instruction_label = tk.Label(
    window,
    text="Choose your move!",
    font=("Arial", 14),
    bg="#f0f4f8"
)
instruction_label.pack(pady=10)


# Button frame
button_frame = tk.Frame(
    window,
    bg="#f0f4f8"
)
button_frame.pack(pady=10)


# Rock button
rock_button = tk.Button(
    button_frame,
    text="Rock",
    font=("Arial", 12),
    width=10,
    command=lambda: play_game("rock")
)
rock_button.pack(side="left", padx=5)


# Paper button
paper_button = tk.Button(
    button_frame,
    text="Paper",
    font=("Arial", 12),
    width=10,
    command=lambda: play_game("paper")
)
paper_button.pack(side="left", padx=5)


# Scissors button
scissors_button = tk.Button(
    button_frame,
    text="Scissors",
    font=("Arial", 12),
    width=10,
    command=lambda: play_game("scissors")
)
scissors_button.pack(side="left", padx=5)


# Display choices
choice_label = tk.Label(
    window,
    text="Choose Rock, Paper or Scissors!",
    font=("Arial", 13),
    bg="#f0f4f8",
    justify="center"
)
choice_label.pack(pady=15)


# Display result
result_label = tk.Label(
    window,
    text="",
    font=("Arial", 16, "bold"),
    bg="#f0f4f8"
)
result_label.pack(pady=10)


# Scoreboard
score_label = tk.Label(
    window,
    text="Wins: 0    Losses: 0    Draws: 0",
    font=("Arial", 13, "bold"),
    bg="#f0f4f8"
)
score_label.pack(pady=15)


# Reset button
reset_button = tk.Button(
    window,
    text="Reset Game",
    font=("Arial", 12),
    width=15,
    bg="#ff6b6b",
    fg="white",
    command=reset_game
)
reset_button.pack(pady=10)


# Start GUI
window.mainloop()