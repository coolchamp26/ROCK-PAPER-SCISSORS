import random

def get_computer_choice():
    return random.choice(["stone", "paper", "scissors"])

def decide_winner(player, computer):
    if player == computer:
        return "draw"
    elif (
        (player == "stone" and computer == "scissors") or
        (player == "scissors" and computer == "paper") or
        (player == "paper" and computer == "stone")
    ):
        return "player"
    else:
        return "computer"

def play_game():
    player_score = 0
    computer_score = 0

    while True:
        player_choice = input("\nEnter stone / paper / scissors (or quit): ").lower()

        if player_choice == "quit":
            break

        if player_choice not in ["stone", "paper", "scissors"]:
            print("Invalid choice. Try again.")
            continue

        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")

        result = decide_winner(player_choice, computer_choice)

        if result == "draw":
            print("It's a draw!")
        elif result == "player":
            print("You win this round!")
            player_score += 1
        else:
            print("Computer wins this round!")
            computer_score += 1

        print(f"Score → You: {player_score} | Computer: {computer_score}")

    print("\nFinal Score")
    print(f"You: {player_score} | Computer: {computer_score}")
    print("Thanks for playing!")

play_game()
