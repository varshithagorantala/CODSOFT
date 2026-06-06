import random

user_score = 0
computer_score = 0

print("=" * 50)
print("🎮 WELCOME TO ROCK, PAPER, SCISSORS 🎮")
print("=" * 50)

while True:
    print("\nChoose one:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    user_choice = input("\nEnter your choice: ").lower()

    if user_choice == "1":
        user_choice = "rock"
    elif user_choice == "2":
        user_choice = "paper"
    elif user_choice == "3":
        user_choice = "scissors"

    if user_choice not in ["rock", "paper", "scissors"]:
        print("❌ Invalid choice! Please try again.")
        continue

    computer_choice = random.choice(["rock", "paper", "scissors"])

    print("\nYour Choice     :", user_choice.capitalize())
    print("Computer Choice :", computer_choice.capitalize())

    if user_choice == computer_choice:
        print("🤝 It's a Tie!")

    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "paper" and computer_choice == "rock")
        or (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("🎉 You Win This Round!")
        user_score += 1

    else:
        print("💻 Computer Wins This Round!")
        computer_score += 1

    print("\n📊 SCORE BOARD")
    print(f"Your Score     : {user_score}")
    print(f"Computer Score : {computer_score}")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("\n🏁 FINAL SCORE")
        print(f"Your Score     : {user_score}")
        print(f"Computer Score : {computer_score}")

        if user_score > computer_score:
            print("🏆 Congratulations! You Won the Game!")
        elif computer_score > user_score:
            print("💻 Computer Won the Game!")
        else:
            print("🤝 The Game Ended in a Tie!")

        print("\nThank you for playing!")
        break