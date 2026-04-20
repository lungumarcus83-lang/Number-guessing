import random
import sys 

DIFICULTIES = {
    "1": ("Easy", 1, 50, 8),
    "2": ("Medium", 1, 100, 10),
    "3": ("Hard", 1, 200, 15)
}

def hot_cold_hint(guess: int, secret: int, last_distance=None):
    dist = abs(guess - secret)

    if dist == 0:
        return "You got it right!", 0

    if last_distance is None:
        if dist <= 5:
            return "Burning hot!", dist
        elif dist <= 15:
            return "Warm!", dist
        elif dist <= 40:
            return "Cool", dist
        else:
            return "Cold", dist

    if dist < last_distance:
        return "Getting warmer", dist
    elif dist > last_distance:
        return "Getting colder", dist
    else:
        return "Same distance", dist


def play_game(name, low, high, max_attempts):
    secret = random.randint(low, high)
    last_distance = None
    guess_left = max_attempts
    attempts_num = 0

    print(f"\nHello, {name}! Guess a number between {low} and {high}")
    print(f"You have {max_attempts} attempts.\n")

    while guess_left > 0:
        raw = input(f"Attempt {attempts_num+1} ({guess_left} left): ").strip()

        try:
            guess = int(raw)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess < low or guess > high:
            print(f"Enter a number between {low} and {high}.")
            continue

        attempts_num += 1

        if guess == secret:
            print(f"🎉 Correct! You got {secret} in {attempts_num} attempts!")
            return True

        guess_left -= 1
        hint, last_distance = hot_cold_hint(guess, secret, last_distance)
        print(hint)

    print(f"\n❌ Out of attempts! The number was {secret}")
    return False


def choose_difficulty():
    print("\nChoose difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    choice = input("Your choice: ").strip()

    if choice not in DIFICULTIES:
        print("Invalid choice. Defaulting to Easy.")
        choice = "1"

    label, low, high, max_attempts = DIFICULTIES[choice]
    return label, low, high, max_attempts


def main():
    name = input("Enter your name: ") or "Player"
    streak = 0
    best_streak = 0

    while True:
        label, low, high, max_attempts = choose_difficulty()

        print(f"\n--- {label} Mode ---")

        if play_game(name, low, high, max_attempts):
            streak += 1
            best_streak = max(best_streak, streak)
        else:
            streak = 0

        print(f"🔥 Current streak: {streak} | 🏆 Best streak: {best_streak}")

        play_again = input("\nPlay again? (y/n): ").strip().lower()
        if play_again != 'y':
            print("Thanks for playing!")
            sys.exit()


if __name__ == "__main__":
    main()