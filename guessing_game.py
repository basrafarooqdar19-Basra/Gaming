import random
import time

def number_guessing_game():
    play_again = "yes"
    while play_again.lower() == "yes":
        print("\n******** GET READY FOR THE ULTIMATE NUMBER GUESSING CHALLENGE! ********\n")
        difficulty = input(">>> Choose your difficulty level: easy, medium, or hard: ")
        if difficulty == "easy":
            max_number = 10
            attempts = 5
            time_limit = 30
        elif difficulty == "medium":
            max_number = 50
            attempts = 3
            time_limit = 20
        else:
            max_number = 100
            attempts = 2
            time_limit = 10

        number_to_guess = random.randint(1, max_number)
        print(f"\n*** I've generated a SECRET NUMBER between 1 and {max_number}...\n")
        print(f"### You have {time_limit} SECONDS to guess the number and WIN BIG!\n")
        start_time = time.time()

        while attempts > 0:
            guess = input(">>> Take a guess and make your fortune: ")
            try:
                guess = int(guess)
            except ValueError:
                print("\n!!! INVALID INPUT! Please enter a number or risk losing your chance!\n")
                continue

            elapsed_time = time.time() - start_time
            if elapsed_time > time_limit:
                print("\nXXX TIME'S UP! You didn't guess the number in time. Better luck next time!\n")
                break

            if guess < number_to_guess:
                print("\n*** Your guess is a bit too small! Try a bigger number.\n")
            elif guess > number_to_guess:
                print("\n*** Your guess is a bit too big! Try a smaller number.\n")
            else:
                print("\n*** CONGRATULATIONS! You guessed the number and WON THE JACKPOT!\n")
                print(f"### You completed the game in {elapsed_time:.2f} seconds. You're a GENIUS!\n")
                break

            attempts -= 1
            print(f"\n--- You have {attempts} ATTEMPTS REMAINING. Don't give up!\n")
            print(f"### Time remaining: {time_limit - int(elapsed_time)} seconds. Make it count!\n")

        if attempts == 0:
            print(f"\n!!! SORRY, YOU RAN OUT OF ATTEMPTS! The number was {number_to_guess}. Don't worry, you can try again!\n")

        play_again = input(">>> Do you want to play again? (yes/no): ")
    print("\n>>> Thanks for playing! Goodbye!\n")

if __name__ == "__main__":
    number_guessing_game()