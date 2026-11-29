"""Warm-up. Replace each `...` with your code.

Run: python 00_precheck/exercises.py
"""


def greet(name):
    """Return "Hello, <name>!" (use an f-string)."""
    return f"Hello, {name}!"


def fizzbuzz(n):
    """Return "Fizz" if n divides by 3, "Buzz" if by 5, "FizzBuzz" if both, else str(n)."""
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


def even_squares(numbers):
    """Return squares of the even numbers (use a list comprehension)."""
    return [n * n for n in numbers if n % 2 == 0]


def word_count(text):
    """Return {word: count}, ignoring case."""
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def safe_divide(a, b):
    """Return a / b, or None when b is 0 (use try/except)."""
    try:
        return a / b
    except ZeroDivisionError:
        return None


CHECKS = [
    (greet, ("Sam",), "Hello, Sam!"),
    (fizzbuzz, (15,), "FizzBuzz"),
    (fizzbuzz, (9,), "Fizz"),
    (fizzbuzz, (10,), "Buzz"),
    (fizzbuzz, (7,), "7"),
    (even_squares, ([1, 2, 3, 4],), [4, 16]),
    (word_count, ("To be or not to be",), {"to": 2, "be": 2, "or": 1, "not": 1}),
    (safe_divide, (6, 3), 2),
    (safe_divide, (1, 0), None),
]

if __name__ == "__main__":
    passed = 0
    for func, args, expected in CHECKS:
        try:
            got = func(*args)
        except Exception as error:
            got = error
        ok = got == expected
        passed += ok
        print("PASS" if ok else "FAIL", f"{func.__name__}{args} -> {got!r}")
    print(f"{passed}/{len(CHECKS)} passed")
