import time


def start_countdown(total_seconds):
    while total_seconds > 0:
        mins, secs = divmod(total_seconds, 60)
        timer_display = f"{mins:02d}:{secs:02d}"
        print(f"\rTime Remaining: {timer_display}", end="", flush=True)
        time.sleep(1)
        total_seconds -= 1

    print("\rTime Remaining: 00:00")
    print("Time's up!")


def countdown_app():
    print("\n=== Countdown Timer ===")
    while True:
        try:
            seconds = int(input("Enter countdown time in seconds: "))
            if seconds <= 0:
                print("Please enter a positive number greater than 0.\n")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter a valid integer.\n")

    start_countdown(seconds)


if __name__ == "__main__":
    countdown_app()
