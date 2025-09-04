import tkinter as tk
import random

# Choices
choices = ["Rock", "Paper", "Scissors"]
emojis = {"Rock": "✊", "Paper": "✋", "Scissors": "✌"}

# Score variables
user_score = 0
computer_score = 0

# Game Logic
def play(user_choice):
    global user_score, computer_score

    computer_choice = random.choice(choices)

    # Determine winner
    if user_choice == computer_choice:
        result = "It's a Tie!"
        color = "blue"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win! 🎉"
        color = "green"
        user_score += 1
    else:
        result = "You Lose! 😢"
        color = "red"
        computer_score += 1

    # Update display
    user_choice_label.config(text=f"Your Choice: {emojis[user_choice]} ({user_choice})")
    computer_choice_label.config(text=f"Computer's Choice: {emojis[computer_choice]} ({computer_choice})")
    result_label.config(text=result, fg=color)
    score_label.config(text=f"⭐ Score ⭐  You: {user_score} | Computer: {computer_score}")

# Reset the game (play again)
def reset_game():
    user_choice_label.config(text="Your Choice: None")
    computer_choice_label.config(text="Computer's Choice: None")
    result_label.config(text="Result: None", fg="black")

# GUI Setup
window = tk.Tk()
window.title("Rock-Paper-Scissors Game 🎮")
window.geometry("500x500")
window.config(bg="#222831")

# Heading
heading = tk.Label(window, text="Rock ✊  Paper ✋  Scissors ✌", font=("Arial", 20, "bold"), bg="#222831", fg="#FFD369")
heading.pack(pady=15)

# Result Labels
user_choice_label = tk.Label(window, text="Your Choice: None", font=("Arial", 14), bg="#222831", fg="white")
user_choice_label.pack(pady=5)

computer_choice_label = tk.Label(window, text="Computer's Choice: None", font=("Arial", 14), bg="#222831", fg="white")
computer_choice_label.pack(pady=5)

result_label = tk.Label(window, text="Result: None", font=("Arial", 18, "bold"), bg="#222831", fg="white")
result_label.pack(pady=20)

# Scoreboard
score_label = tk.Label(window, text="⭐ Score ⭐  You: 0 | Computer: 0", font=("Arial", 14, "bold"), bg="#393E46", fg="#FFD369", pady=10, padx=20)
score_label.pack(pady=10)

# Buttons for User Choices
button_frame = tk.Frame(window, bg="#222831")
button_frame.pack(pady=20)

rock_button = tk.Button(button_frame, text="✊ Rock", width=12, font=("Arial", 14, "bold"), bg="#FFD369", fg="black", relief="raised", bd=5, command=lambda: play("Rock"))
rock_button.grid(row=0, column=0, padx=15)

paper_button = tk.Button(button_frame, text="✋ Paper", width=12, font=("Arial", 14, "bold"), bg="#FFD369", fg="black", relief="raised", bd=5, command=lambda: play("Paper"))
paper_button.grid(row=0, column=1, padx=15)

scissors_button = tk.Button(button_frame, text="✌ Scissors", width=12, font=("Arial", 14, "bold"), bg="#FFD369", fg="black", relief="raised", bd=5, command=lambda: play("Scissors"))
scissors_button.grid(row=0, column=2, padx=15)

# Play Again + Exit
action_frame = tk.Frame(window, bg="#222831")
action_frame.pack(pady=20)

play_again_button = tk.Button(action_frame, text="🔄 Play Again", font=("Arial", 12, "bold"), bg="green", fg="white", relief="raised", bd=4, command=reset_game)
play_again_button.grid(row=0, column=0, padx=15)

exit_button = tk.Button(action_frame, text="❌ Exit Game", font=("Arial", 12, "bold"), bg="red", fg="white", relief="raised", bd=4, command=window.quit)
exit_button.grid(row=0, column=1, padx=15)

# Run GUI
window.mainloop()
