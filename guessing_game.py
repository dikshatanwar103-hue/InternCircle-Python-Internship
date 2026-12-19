
import random

print("===== NUMBER GUESSING GAME =====")

computer = random.randint(1, 100)

attempts = 0
score = 100
max_attempts = 7

while attempts < max_attempts:

    try:
        human = int(input("Enter a number between 1 and 100: "))

    except ValueError:
        print("Please enter a valid number!")
        continue

    if human < 1 or human > 100:
        print("Please enter a number between 1 and 100!")
        continue

    attempts += 1

    if human == computer:
        print("\nCongratulations! Correct Guess!")
        print("Your score:", score)
        break

    elif human > computer:
        print("Too High! Pick a smaller number.")

    else:
        print("Too Low! Pick a bigger number.")

    score -= 10
    print("Remaining score:", score)

else:
    print("\nGame Over!")
    print("The correct number was:", computer)
    print("Final score: 0")

print("Attempts used:", attempts)
