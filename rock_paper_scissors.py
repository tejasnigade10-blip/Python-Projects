############ rock paper scissors###################




while True:
    import random
    choices = ["rock","paper","scissors"]
    computer_choice = random.choice(choices)
    hum_choice = input("Enter rock paper or scissors:- ")
    print(f"Computer = {computer_choice}")
    print(f"You = {hum_choice}")
    if computer_choice == hum_choice :
            print("Its an draw!")

    elif computer_choice == "rock" and hum_choice == "paper" :
            print("You won with an paper!!")

    elif computer_choice == "paper" and hum_choice == "scissors" :
            print("you won with an scissors!!")

    elif computer_choice == "scissors" and hum_choice == "rock" :
            print("You won with an rock!!")

    elif hum_choice == "rock" and computer_choice == "paper" :
            print("computer wins with paper!!")

    elif hum_choice == "paper" and computer_choice == "scissors" :
            print("computer wins with scissors!!")

    elif hum_choice == "scissors" and computer_choice == "rock" :
            print("computer wins with rock!!")
    else :
            print("Please enter an correct choice")

    play = input("Wanna play again? (y/n)")

    if play == "n":
            print("Thanks for playing")
            break
