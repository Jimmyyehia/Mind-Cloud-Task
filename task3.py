import random
print("Welcome player")
score = 0
rounds = 0
wins = 0
while True:
    secret = random.randint(1, 100)
    print("I'm thinking of a number between 1 and 100.")
    print("You have 6 attempts to guess it.")
    guessed = False
    for attempt in range(1, 7):
        guess = int(input("Attempt " + str(attempt) + "/6 Enter your guess: "))
        if guess == secret:
            guessed = True
            left = 6 - attempt
            points = left + 1
            print("Congratulations! You guessed the number")
            print("Guesses remaining: " + str(left) + " Multiplier: x" + str(points) + " Points earned: " + str(points))
            score += points
            print("Current Score: " + str(score))
            break
        if guess < secret - 5:
            print("Too low")
        elif guess > secret + 5:
            print("Too high")
        elif guess < secret:
            print("Higher")
        else:
            print("Lower")
    if not guessed:
        print("Out of attempts. The secret number was " + str(secret) + ".")
    rounds += 1
    if guessed:
        wins += 1
    again = input("Play another round? (y/n): ")
    if again.lower() != "y":
        break
print("Rounds Played: " + str(rounds) + " Rounds Won: " + str(wins) + " Final Score: " + str(score))
