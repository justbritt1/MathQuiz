# P5HW2 - Math Quiz
# 7/12/2022
# CTI-110
# Brittany Smith

import random


def main():
    # Start the quiz menu when the program runs.
    menu()


def menu():
    print("Welcome to Math Quiz")
    repeat = 1

    # Keep showing the menu until the user chooses to exit.
    while repeat != 0:
        print()
        print()

        # Display the available menu choices.
        print("MAIN MENU")
        print("----------")
        print("1. Adding Random Numbers")
        print("2. Subtracting Random Numbers")
        print("3. Exit")
        print()

        choice = input("Please choose one of the menu options: ")

        if choice == '1':
            print("Add Number")
            addNumbers()
        elif choice == '2':
            print("Subtract Numbers")
            subtractNumbers()
        elif choice == '3':
            # Set repeat to 0 to end the menu loop.
            repeat = 0
        else:
            # Notify the user and allow another menu selection.
            print("Not a valid entry")
            print("Try again")
            repeat = 1

    # Display a farewell message after the menu loop ends.
    print("Thank you for Playing...")
    print('Bye')


def addNumbers():
    # Start the guess count at 1 for the user's first guess.
    count = 1

    # Generate two random numbers from 1 through 11.
    num1 = random.randint(1, 11)
    num2 = random.randint(1, 11)

    # Display the addition problem.
    print(num1)
    print('+', num2)

    # Calculate the correct answer.
    answer = num1 + num2
    user_input = int(input("Enter Answer.\n"))

    # Repeat until the user's guess matches the correct answer.
    while user_input != answer:
        if user_input < answer:
            print("Sorry guess is too low.")
            count += 1
        else:
            print("Sorry, guess is too high. \n")
            count += 1

        user_input = int(input('Try again: '))

    # Report success and the number of guesses.
    print("Congratulations!!!! your answer is correct..")
    print("Number of guesses:", count)


def subtractNumbers():
    # Start the guess count at 1 for the user's first guess.
    count = 1

    # Generate two random numbers from 1 through 11.
    num1 = random.randint(1, 11)
    num2 = random.randint(1, 11)

    # Display the subtraction problem.
    print(num1)
    print('-', num2)

    # Calculate the correct answer.
    answer = num1 - num2
    user_input = int(input("Enter Answer.\n"))

    # Repeat until the user's guess matches the correct answer.
    while user_input != answer:
        if user_input < answer:
            print("Sorry guess is too low.")
            count += 1
        else:
            print("Sorry, guess is too high. \n")
            count += 1

        user_input = int(input('Try again: '))

    # Report success and the number of guesses.
    print("Congratulations!!!! your answer is correct..")
    print("Number of guesses:", count)


# Run the main function to start the program.
main()
