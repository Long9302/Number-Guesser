import random

def choose_difficulty():
    print("Choose difficulty:")
    print("1. Easy (1–50, 10 attempts)")
    print("2. Medium (1–100, 7 attempts)")
    print("3. Hard (1–200, 5 attempts)")

    while True:
        choice = input("Enter 1, 2, or 3: ").strip()
        if choice == "1":
            return 50, 10
        elif choice == "2":
            return 100, 7
        elif choice == "3":
            return 200, 5
        else:
            print("Invalid choice, try again.")

def play_game():
    max_num, attempts = choose_difficulty()
    secret = random.randint(1, max_num)
    score = attempts * 10

    print(f"\nI'm thinking of a number between 1 and {max_num}...")

    while attempts > 0:
        try:
            guess = int(input(f"Attempts left ({attempts}): "))
        except ValueError:
            print("Enter a valid number!")
            continue

        if guess == secret:
            print(f"🎉 Correct! Your score: {score}")
            return score

        elif guess < secret:
            print("Too low ⬇️")
        else:
            print("Too high ⬆️")

        attempts -= 1
        score -= 10

        # Hint system (gets more helpful later)
        if attempts == 3:
            hint = "even" if secret % 2 == 0 else "odd"
            print(f"💡 Hint: The number is {hint}")
        elif attempts == 1:
            print(f"💡 Last hint: It's between {secret-5} and {secret+5}")

    print(f"❌ Game over! The number was {secret}")
    return 0

def main():
    total_score = 0

    print("=== Number Guessing Game ===")

    while True:
        total_score += play_game()
        again = input("\nPlay again? (y/n): ").lower()

        if again != "y":
            break

    print(f"\nFinal total score: {total_score}")
    print("Thanks for playing!")

if __name__ == "__main__":
    main()