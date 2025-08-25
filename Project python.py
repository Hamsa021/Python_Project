#python quiz game

ques = ("how many elements in the periodic table :",
        "which animal lays the largest eggs :",
        "how many bones are in the human body:",
        "which planet in the solar system is the hottest :")


options = (("A. 116","B. 117","C. 118","D. 119"),
           ("A. whale","B. crocodile","C. elephant","D. ostrich"),
           ("A. 206","B. 207","C 208","D 209"),
           ("A. mercury","B. venus","C. earth","D. mars") )

ans = ("C","D","A","B")
guesses = []
score = 0
ques_num = 0

for question in ques:
    print("---------")
    print(question)
    for option in options[ques_num]:
        print(option)

    guess=input("Enter your guess:").upper()
    guesses.append(guess)
    if guess==ans[ques_num]:
        score+=1
        print("Correct!")
    else:
        print("Incorrect!")
        print(f"{ans[ques_num]} was correct!")
    ques_num+=1

print("RESULTS")

print("ans:",end="")
for answer in ans:
    print(answer,end="")
print()

print("guesses:",end="")
for guess in guesses:
    print(guess,end="")
print()

score=int(score/len(ques)*100)

print(f"Your score is {score}%")
#
# #rock, paper,scissors game
#
import random

options=("rock","paper","scissor")
running = True

while running:

    player=None
    computer=random.choice(options)

    while player not in options:
        player=input("enter a choice (rock, paper, scissor): ")

    print(f"player :{player}")
    print(f"computer :{computer}")

    if player == computer:
        print("draw")
    elif player == "rock" and computer == "scissor":
        print("you win")
    elif player == "paper" and computer == "rock":
        print("you win")
    elif player == "scissor" and computer == "paper":
        print("you win")
    else:
        print("you lose")

    if not input("play again? (y/n)").lower()=="y":
        running=False

print("Thank you for playing")

#banking program

def show_balance(balance):
    print(f"Balance: {balance:.2f}")


def deposit(balance):
    amtt = float(input("Enter amount to deposit: "))

    if amtt<0:
        print("enter a valid amt")
        return 0
    else:
        print(f"Deposited amount is: {amtt}")
        return amtt


def withdraw(balance):
    amt=float(input("Enter amount to withdraw: "))

    if amt>balance:
        print("You don't have enough funds to withdraw")
        return 0

    elif amt<0:
        print("amt must be greater than 0")
        return 0
    else:
        amtt = balance-amt
        print(f"Remaining amount is: {amtt}")
        return amt

def main():
    balance = 0
    is_running = True


    while is_running:
        print("banking program")
        print("--Show Balance--")
        print("--Deposit--")
        print("--Withdrawal--")
        print("--exit--")

        choice=input("enter your choice:")
        if choice=='1':
            show_balance(balance)
        elif choice=='2':
#            balance+= deposit(balance)
        elif choice=='3':
           balance-= withdraw(balance)
        elif choice=='4':
            is_running=False
        else:
            print("invalid choice")

    print("hv a nice day")

if __name__=='__main__':
    main()

#python alaram clock

import time
import datetime

def set_alaram(alaram_time):
    print(f"alaram set for {alaram_time}")
    is_running = True

    while is_running:
        current_time=datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)

        if current_time == alaram_time:
            print("alaram is running")

        time.sleep(1)

if __name__ == '__main__':
    alaram_time=input("Enter alaram time (HH:MM:SS) : ")
    set_alaram(alaram_time)

# number guessing game

import random

def play_game():
    print("\n Welcome to the Number Guessing Game!")
    print("I have chosen a number between 1 and 100.")
    print("You have 7 attempts to guess it correctly.")

    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    while attempts < max_attempts:
        try:
            guess = int(input(f"\nAttempt {attempts+1}: Enter your guess: "))
        except ValueError:
            print(" Please enter a valid number!")
            continue

        attempts += 1

        if guess == secret_number:
            print(f"Correct! You guessed it in {attempts} attempts.")
            break
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

        if abs(secret_number - guess) <= 5:
            print("You're very close!")
        elif abs(secret_number - guess) <= 10:
            print("You're close!")

        if secret_number % 2 == 0:
            print("Hint: The number is EVEN.")
        else:
            print("Hint: The number is ODD.")

    else:
        print(f"\n Out of attempts! The number was {secret_number}.")

while True:
    play_game()
    again = input("\nDo you want to play again? (y/n): ").lower()
    if again != "yes":
        print("Thanks for playing!")
        break

