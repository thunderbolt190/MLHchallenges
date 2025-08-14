import random

options = ["Rock", "Paper", "Scissors"]

def main():
    choice = input("Enter Rock, Paper, or Scissors: ").strip().capitalize()
    if choice not in options:
        print("Invalid choice. Please try again.")
        main()
    else:
        comp_choice = random.choice(options)
        print(f"Computer chose: {comp_choice}")
        if choice == comp_choice:
            print("It's a tie!")
            main()
        elif (choice == "Rock" and comp_choice == "Scissors") or \
             (choice == "Paper" and comp_choice == "Rock") or \
             (choice == "Scissors" and comp_choice == "Paper"):
            print("You win!")
        else:
            print("You lose!")
        print("PLay again? (yes/no)")
        play_again = input().strip().lower()
        if play_again == 'yes':
            main()
        else:
            print("Thanks for playing!")