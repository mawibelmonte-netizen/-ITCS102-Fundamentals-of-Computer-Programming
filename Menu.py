#MENUdo Sheesh

import os


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def main_menu():
    while True:
        clear_screen()
        print("=====================================")
        print("MAWI - INTERACTIVE MENU FINAL PROJECT")
        print("=====================================")
        print("1. Print Statements")
        print("2. Variables")
        print("3. Operators")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Lists")
        print("7. Functions")
        print("8. Exit")
        print("=====================================")

        option = input("Enter your selected option (1-8): ")

        if option == "1":
            print_statements_program()
        elif option == "2":
            variables_program()
        elif option == "3":
            operators_program()
        elif option == "4":
            conditionals_program()
        elif option == "5":
            loops_program()
        elif option == "6":
            lists_program()
        elif option == "7":
            functions_program()
        elif option == "8":
            print("Thanks for exploring Python fundamentals with Mawi!")
            break
        else:
            print("Please choose a number from 1-8.")
            input("Press Enter to try again...")


# Menus

def print_statements_menu():
    print("\n======= PRINT STATEMENTS MENU ========")
    print('1. Printing Statements')
    print('2. Printing Multiple Lines')
    print('3. Printing With Variables')
    print("4. Back To Main Menu")
    print()


def variables_menu():
    print("\n======= VARIABLES MENU ========")
    print('1. String Variable')
    print('2. Integer Variable')
    print('3. Multiple Variables')
    print("4. Back To Main Menu")
    print()


def operators_menu():
    print("\n======= OPERATORS MENU ========")
    print('1. Arithmetic Operators')
    print('2. Comparison Operators')
    print('3. Logical Operators')
    print("4. Back To Main Menu")
    print()


def conditionals_menu():
    print("\n======= CONDITIONALS MENU ========")
    print('1. If Statement')
    print('2. If-Else Statement')
    print('3. Elif Statement')
    print("4. Back To Main Menu")
    print()


def loops_menu():
    print("\n======= LOOPS MENU ========")
    print('1. For Loop')
    print('2. While Loop')
    print('3. Break Statement')
    print('4. Continue Statement')
    print("5. Back To Main Menu")
    print()


def lists_menu():
    print("\n======= LISTS MENU ========")
    print('1. Creating Lists')
    print('2. Accessing List Elements')
    print('3. Modifying Lists')
    print("4. Back To Main Menu")
    print()


def functions_menu():
    print("\n======= FUNCTIONS MENU ========")
    print('1. Defining Functions')
    print('2. Calling Functions')
    print('3. Function Parameters')
    print("4. Back To Main Menu")
    print()


# Programs for each sub-menu

def print_statements_program():
    while True:
        clear_screen()
        print_statements_menu()
        option = input("Enter your selected option (1-4): ")
        clear_screen()

        if option == "1":
            print('|||Printing Statements|||')
            print("------------------------------")
            print('Use print() to display a message.')
            print("\nExample:")
            print('print("Welcome to Mawi\'s Python journey!")')
            print("\nOutput:")
            print("Welcome to Mawi's Python journey!")

        elif option == "2":
            print('|||Printing Multiple Lines|||')
            print("------------------------------")
            print('Triple quotes can hold several lines.')
            print("\nExample:")
            print('print("""Code with patience,\nLearn every day,\nKeep moving forward.""")')
            print("\nOutput:")
            print('Code with patience,\nLearn every day,\nKeep moving forward.')

        elif option == "3":
            print('|||Printing With Variables|||')
            print("------------------------------")
            print('A variable stores a value you can print.')
            print("\nExample:")
            print('nickname = "Mawi"\nprint("Greetings,", nickname)')
            print("\nOutput:")
            print('Greetings, Mawi')

        elif option == "4":
            break
        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to continue...")


def variables_program():
    while True:
        clear_screen()
        variables_menu()
        option = input("Enter your selected option (1-4): ")
        clear_screen()

        if option == "1":
            print('|||String Variable|||')
            print("------------------------------")
            print('A string holds text inside quotes.')
            print("\nExample:")
            print('student = "Mawi"\nprint(student)')
            print("\nOutput:")
            print('Mawi')

        elif option == "2":
            print('|||Integer Variable|||')
            print("------------------------------")
            print('An integer is a whole number.')
            print("\nExample:")
            print('units = 24\nprint(units)')
            print("\nOutput:")
            print('24')

        elif option == "3":
            print('|||Multiple Variables|||')
            print("------------------------------")
            print('Combine several values in one print statement.')
            print("\nExample:")
            print('student = "Mawi"\nunits = 24\nprint(student, units)')
            print("\nOutput:")
            print('Mawi 24')

        elif option == "4":
            break
        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to continue...")


def operators_program():
    while True:
        clear_screen()
        operators_menu()
        option = input("Enter your selected option (1-4): ")
        clear_screen()

        if option == "1":
            print('|||Arithmetic Operators|||')
            print("------------------------------")
            print('Use +, -, *, and / to calculate.')
            print("\nExample:")
            print('first = 18\nsecond = 6\nprint(first + second)\nprint(first - second)\nprint(first * second)\nprint(first / second)')
            print("\nOutput:")
            print('24\n12\n108\n3.0')

        elif option == "2":
            print('|||Comparison Operators|||')
            print("------------------------------")
            print('Compare values and receive True or False.')
            print("\nExample:")
            print('first = 18\nsecond = 6\nprint(first == second)\nprint(first != second)\nprint(first > second)\nprint(first < second)')
            print("\nOutput:")
            print('False\nTrue\nTrue\nFalse')

        elif option == "3":
            print('|||Logical Operators|||')
            print("------------------------------")
            print('and, or and not combine Boolean values.')
            print("\nExample:")
            print('is_student = True\nis_absent = False\nprint(is_student and is_absent)\nprint(is_student or is_absent)\nprint(not is_student)')
            print("\nOutput:")
            print('False\nTrue\nFalse')

        elif option == "4":
            break
        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to continue...")


def conditionals_program():
    while True:
        clear_screen()
        conditionals_menu()
        option = input("Enter your selected option (1-4): ")
        clear_screen()

        if option == "1":
            print('|||If Statement|||')
            print("------------------------------")
            print('An if block runs only when its check is True.')
            print("\nExample:")
            print('score = 88\nif score >= 75:\n    print("Passing mark achieved")')
            print("\nOutput:")
            print('Passing mark achieved')

        elif option == "2":
            print('|||If-Else Statement|||')
            print("------------------------------")
            print('Choose between a true branch and an alternative.')
            print("\nExample:")
            print('temperature = 30\nif temperature < 25:\n    print("Cool day")\nelse:\n    print("Warm day")')
            print("\nOutput:")
            print('Warm day')

        elif option == "3":
            print('|||Elif Statement|||')
            print("------------------------------")
            print('Use elif to test another condition.')
            print("\nExample:")
            print('score = 82\nif score >= 90:\n    print("Outstanding")\nelif score >= 80:\n    print("Very good")\nelse:\n    print("Keep improving")')
            print("\nOutput:")
            print('Very good')

        elif option == "4":
            break
        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to continue...")


def loops_program():
    while True:
        clear_screen()
        loops_menu()
        option = input("Enter your selected option (1-5): ")
        clear_screen()

        if option == "1":
            print('|||For Loop|||')
            print("------------------------------")
            print('Repeat a block a fixed number of times.')
            print("\nExample:")
            print('for step in range(2, 7):\n    print(step)')
            print("\nOutput:")
            print('2\n3\n4\n5\n6')

        elif option == "2":
            print('|||While Loop|||')
            print("------------------------------")
            print('Repeat a block while a condition holds.')
            print("\nExample:")
            print('repeats = 1\nwhile repeats <= 3:\n    print("Practice makes progress")\n    repeats += 1')
            print("\nOutput:")
            print('Practice makes progress\nPractice makes progress\nPractice makes progress')

        elif option == "3":
            print('|||Break Statement|||')
            print("------------------------------")
            print('break exits a loop early.')
            print("\nExample:")
            print('for step in range(2, 7):\n    if step == 5:\n        break\n    print(step)')
            print("\nOutput:")
            print('2\n3\n4')

        elif option == "4":
            print('|||Continue Statement|||')
            print("------------------------------")
            print('continue skips one iteration.')
            print("\nExample:")
            print('for step in range(2, 7):\n    if step == 4:\n        continue\n    print(step)')
            print("\nOutput:")
            print('2\n3\n5\n6')

        elif option == "5":
            break
        else:
            print("PLEASE CHOOSE FROM 1-5 ONLY!!")

        input("\nPress Enter to continue...")


def lists_program():
    while True:
        clear_screen()
        lists_menu()
        option = input("Enter your selected option (1-4): ")
        clear_screen()

        if option == "1":
            print('|||Creating Lists|||')
            print("------------------------------")
            print('Lists store multiple values in square brackets.')
            print("\nExample:")
            print('subjects = ["Python", "Web Design", "Networking"]\nprint(subjects)')
            print("\nOutput:")
            print("['Python', 'Web Design', 'Networking']")

        elif option == "2":
            print('|||Accessing List Elements|||')
            print("------------------------------")
            print('List indexes start at zero.')
            print("\nExample:")
            print('subjects = ["Python", "Web Design", "Networking"]\nprint(subjects[0])\nprint(subjects[2])')
            print("\nOutput:")
            print('Python\nNetworking')

        elif option == "3":
            print('|||Modifying Lists|||')
            print("------------------------------")
            print('Edit, append and remove list items.')
            print("\nExample:")
            print('subjects = ["Python", "Web Design", "Networking"]\nsubjects[1] = "Databases"\nsubjects.append("Cybersecurity")\nsubjects.remove("Python")\nprint(subjects)')
            print("\nOutput:")
            print("['Databases', 'Networking', 'Cybersecurity']")

        elif option == "4":
            break
        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to continue...")


def functions_program():
    while True:
        clear_screen()
        functions_menu()
        option = input("Enter your selected option (1-4): ")
        clear_screen()

        if option == "1":
            print('|||Defining Functions|||')
            print("------------------------------")
            print('def creates a named reusable block.')
            print("\nExample:")
            print('def welcome():\n    print("Welcome to MAWI.DEV!")')
            print("\nOutput:")
            print('(No output until the function is called.)')

        elif option == "2":
            print('|||Calling Functions|||')
            print("------------------------------")
            print('Call the function using parentheses.')
            print("\nExample:")
            print('def welcome():\n    print("Welcome to MAWI.DEV!")\n\nwelcome()')
            print("\nOutput:")
            print('Welcome to MAWI.DEV!')

        elif option == "3":
            print('|||Function Parameters|||')
            print("------------------------------")
            print('Pass an argument to a named parameter.')
            print("\nExample:")
            print('def welcome(visitor):\n    print("Hello,", visitor)\n\nwelcome("Mawi")')
            print("\nOutput:")
            print('Hello, Mawi')

        elif option == "4":
            break
        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main_menu()