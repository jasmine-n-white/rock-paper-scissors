# create a simple rock, paper, and scissors game
# provide a welcome message
# get the user's choice and computer's choice, compare them and print the results
# ask the user if they would like to play again, and repeat if they do
# say goodbye and end the game when the user does not want to play again

import random

def game():
    print("Welcome to Rock, Paper, Scissors!")
    while True:
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")
        result = determine_winner(user_choice, computer_choice)
        print(result)
        
        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again not in ['yes', 'y']:
            print("Goodbye!")
            break

def get_user_choice():
    choices = ['rock', 'paper', 'scissors']
    while True:
        user_input = input("Enter rock, paper, or scissors: ").lower()
        if user_input in choices:
            return user_input
        else:
            print("Invalid choice. Please try again.")
def get_computer_choice():
    choices = ['rock', 'paper', 'scissors']
    return random.choice(choices)

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "It's a tie!"
    
    # Define winning conditions for the user
    winning_conditions = {
        'rock': 'scissors',
        'paper': 'rock',
        'scissors': 'paper'
    }
    
    if winning_conditions[user_choice] == computer_choice:
        return "You win!"
    else:
        return "Computer wins!"

if __name__ == "__main__":
    game()
