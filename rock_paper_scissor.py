#Rock, Paper, Sessor Game

#For random choice
import random

#User input
playerchoice=(input('''
1. Rock
2. Paper
3. Scissor
Enter your choice : ''')).strip().lower()

#Computer choice
computer=random.choice([1,2,3])

#Game functioning dict
game={1:"rock", 2:"paper", 3:"scissor"}
gamerev={"rock":1, "paper":2, "scissor":3}

player=gamerev[playerchoice]

#Vaildation
if playerchoice not in gamerev:
    print("Enter a valid choice!")

#Both side choices
print(f"You chose {playerchoice} and computer chose {game[computer]}")

#Game Code
if player==computer:
    print("It's a draw.")

elif player==1 or player==2 or player==3:
    
    if player==1 and computer==2:
        print("You Loose!")

    elif player==2 and computer==3:
        print("You Loose!")

    elif player==3 and computer==1:
        print("You Loose!")

    elif player==1 and computer==3:
        print("You Win!")

    elif player==2 and computer==1:
        print("You Win!")

    elif player==3 and computer==2:
        print("You Win!")

else:
    print("Enter a valid choice.")
