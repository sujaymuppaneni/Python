import random

def play_game():
    secret = random.randint(1, 100)
    print("I've picked a number between 1 and 100. can you guess it?")

    tries = 0

    while True:
        try:
            guess = int(input("your guess: "))
        except ValueError:
            print('enter a whole number')
            continue

        tries += 1

        if guess == secret:
            print(f'correct!you got it in {tries} tries.')
            break
        elif guess > secret:
            print("Lower")
        else:
            print("Higher")

def main():
    while True:
        play_game()
        again = input("whana play again 'y/n': ").lower()

        if again != "y":
            print('Thanks for playing')
            break

main()