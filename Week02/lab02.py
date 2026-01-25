import random

choices = ["Rock", "Paper", "Scissors"]
playerScore = 0
computerScore = 0

while True:
    print("Please enter a choice: 1 = Rock, 2 = Paper, 3 = Scissors")
    try:
        playerChoice = int(input())
    except ValueError:
        print("Invalid choice")
    else:
        if not(1 <= playerChoice <= 3):
            print("Invalid choice")
        else:
            computerChoice = random.randint(1, 3)
            playerChoiceStr = choices[playerChoice - 1]
            computerChoiceStr = choices[computerChoice - 1]
            print("You chose " + playerChoiceStr + ", computer chose " + computerChoiceStr)
            difference = playerChoice - computerChoice
            print(difference)
            if difference == 0:
                print("It's a tie!")
            elif difference == 1 or difference == -2:
                print(playerChoiceStr + " beats " + computerChoiceStr + " - You win!")
                playerScore += 1
            else:
                print("You lose!")
                computerScore += 1
            print("\nScores\nPlayer: " + str(playerScore) + "\nComputer: " + str(computerScore) + "\n")