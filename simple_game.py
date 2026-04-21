import random

# Function to get computer choice
def get_computer_choice():
    choices = ["stone", "paper", "scissors"]
    return random.choice(choices)

# Function to decide winner
def decide_winner(user, computer):
    if user == computer:
        return "It's a draw!"
    elif (user == "stone" and computer == "scissors") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissors" and computer == "paper"):
        return "You win!"
    else:
        return "Computer wins!"

# Function to play one round
def play_round():
    user_choice = input("Enter stone, paper, or scissors: ").lower()
    
    if user_choice not in ["stone", "paper", "scissors"]:
        print("Invalid choice. Try again.")
        return
    
    computer_choice = get_computer_choice()
    
    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")
    
    result = decide_winner(user_choice, computer_choice)
    print(result)

# Main menu function
def main_menu():
    while True:
        print("\n--- MENU ---")
        print("1. Play Stone-Paper-Scissors")
        print("2. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            play_round()
        elif choice == "2":
            print("Thanks for playing!")
            break
        else:
            print("Invalid option. Try again.")

# Run the game
main_menu()