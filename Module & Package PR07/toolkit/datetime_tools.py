from datetime import datetime, date
import time


def show_current_datetime():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def date_difference(first, second):
    d1 = date.fromisoformat(first)
    d2 = date.fromisoformat(second)

    return abs((d2 - d1).days)


def format_date(date_value, pattern):
    d = date.fromisoformat(date_value)
    return d.strftime(pattern)


def stopwatch():
    input("Press Enter to start...")
    start = time.perf_counter()

    input("Press Enter to stop...")
    end = time.perf_counter()

    print("Elapsed Time:", round(end - start, 2), "seconds")


def countdown_timer(seconds):
    if seconds < 0:
        raise ValueError("Seconds cannot be negative")

    while seconds > 0:
        print("Time remaining:", seconds)
        time.sleep(1)
        seconds -= 1

    print("Time's up!")
