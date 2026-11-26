"""Personal Mini-Toolkit - Week 8 Final Project."""

import random


# Tool 1: Manages a session task list where the user can add, view, and remove tasks.
def quick_task_list(tasks: list[str]) -> None:
    """Run an interactive mini-menu for managing a live list of tasks."""
    print("\n--- Quick Task List ---")
    while True:
        print("a. Add a task")
        print("v. View tasks")
        print("r. Remove a task")
        print("b. Back to main menu")
        action = input("Choose an option (a/v/r/b): ").strip().lower()

        if action == "a":
            task = input("Enter new task: ").strip()
            if task:
                tasks.append(task)
                print(f"Added '{task}'. You now have {len(tasks)} task(s).")
            else:
                print("Task cannot be empty. Nothing was added.")
        elif action == "v":
            if not tasks:
                print("Your task list is currently empty.")
            else:
                print("Your current tasks:")
                for index, item in enumerate(tasks, start=1):
                    print(f"  {index}. {item}")
        elif action == "r":
            if not tasks:
                print("No tasks to remove.")
            else:
                for index, item in enumerate(tasks, start=1):
                    print(f"  {index}. {item}")
                choice = input("Enter the task number to remove: ").strip()
                if choice.isdigit():
                    task_num = int(choice)
                    if 1 <= task_num <= len(tasks):
                        removed = tasks.pop(task_num - 1)
                        print(f"Removed '{removed}' from your list.")
                    else:
                        print(f"Please enter a number between 1 and {len(tasks)}.")
                else:
                    print("Invalid number. Please enter digits only.")
        elif action == "b":
            print("Returning to main menu...")
            break
        else:
            print(f"'{action}' is not a valid option. Please choose a, v, r, or b.")


# Tool 2: Runs a number-guessing game loop with conditionals and attempt tracking.
def number_guess_challenge() -> None:
    """Let the user guess a secret number between 1 and 20."""
    print("\n--- Number Guess Challenge ---")
    secret_number = random.randint(1, 20)
    attempts = 0
    print("I am thinking of a number between 1 and 20. Type 'q' to exit this game.")

    while True:
        raw_guess = input("Your guess: ").strip().lower()
        if raw_guess == "q":
            print(f"Game exited early. The secret number was {secret_number}.")
            break

        if not raw_guess.isdigit():
            print("Please enter a whole number between 1 and 20 (or 'q' to quit).")
            continue

        guess = int(raw_guess)
        attempts += 1

        if guess < 1 or guess > 20:
            print(f"{guess} is outside 1-20. Try a number in range.")
        elif guess < secret_number:
            print("Too low! Try a higher number.")
        elif guess > secret_number:
            print("Too high! Try a lower number.")
        else:
            print(f"Spot on! You guessed {secret_number} in {attempts} attempt(s)!")
            break


# Tool 3: Evaluates a numeric score (0-100) using conditionals to return a grade and tip.
def study_score_checker() -> None:
    """Convert a score from 0 to 100 into a letter grade and study recommendation."""
    print("\n--- Study Score & Grade Checker ---")
    raw_score = input("Enter your score (0-100): ").strip()

    try:
        score = float(raw_score)
    except ValueError:
        print(f"'{raw_score}' is not a valid number. Please enter a score from 0 to 100.")
        return

    if score < 0 or score > 100:
        print(f"Score {score} is out of range. Enter a value between 0 and 100.")
        return

    if score >= 80:
        grade = "A"
        tip = "Strong mastery! Teach a concept aloud or tackle harder practice problems."
    elif score >= 70:
        grade = "B"
        tip = "Solid work! Review any missed questions and summarize key takeaways."
    elif score >= 60:
        grade = "C"
        tip = "Fair progress. Revisit weak topics and do short daily practice sets."
    elif score >= 50:
        grade = "D"
        tip = "Passing, but shaky. Break core topics into small steps and ask for help early."
    else:
        grade = "F"
        tip = "Needs extra support. Start from the basics and review examples step by step."

    print(f"Score: {score:.1f}/100 | Grade: {grade}")
    print(f"Study Tip: {tip}")


def display_menu() -> None:
    """Print the main toolkit menu."""
    print("\n=== Personal Mini-Toolkit ===")
    print("1. Quick Task List")
    print("2. Number Guess Challenge")
    print("3. Study Score & Grade Checker")
    print("4. Quit")


def main() -> None:
    """Run the main menu loop until the user chooses Quit."""
    print("Welcome to your Personal Mini-Toolkit! Let's get things done.")
    session_tasks: list[str] = []

    while True:
        display_menu()
        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            quick_task_list(session_tasks)
        elif choice == "2":
            number_guess_challenge()
        elif choice == "3":
            study_score_checker()
        elif choice == "4":
            print("Goodbye! Thanks for using the Personal Mini-Toolkit. Keep building!")
            break
        else:
            print(f"'{choice}' is not on the menu. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()