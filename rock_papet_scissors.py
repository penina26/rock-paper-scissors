import random

choices = ["rock", "paper", "scissors"]
shortcuts = {"r": "rock", "p": "paper", "s": "scissors"}

target_score = 5
player_score = 0
computer_score = 0
ties = 0

print(f"Rock Paper Scissors — first to {target_score} wins!\n")

while player_score < target_score and computer_score < target_score:
    raw = input("Choose rock/paper/scissors (or r/p/s): ").strip().lower()
    player_choice = shortcuts.get(raw, raw)

    if player_choice not in choices:
        print("Invalid choice. Try: r/p/s or rock/paper/scissors.\n")
        continue

    computer_choice = random.choice(choices)

    print("You:", player_choice)
    print("Computer:", computer_choice)

    if player_choice == computer_choice:
        print("Tie!\n")
        ties += 1

    elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "paper" and computer_choice == "rock") or \
         (player_choice == "scissors" and computer_choice == "paper"):
        print("Player wins this round!\n")
        player_score += 1

    else:
        print("Computer wins this round!\n")
        computer_score += 1

    print(f"Score -> Player: {player_score} | Computer: {computer_score} | Ties: {ties}\n")

print("=== Game Over ===")
print(f"Final Score -> Player: {player_score} | Computer: {computer_score} | Ties: {ties}")
print("🎉 Overall Winner: Player!" if player_score == target_score else "💻 Overall Winner: Computer!")