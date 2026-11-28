"""Warm-up. Replace each `...` with your code.

Run: python 00_precheck/exercises.py
"""


def greet(name):
    """Return "Hello, <name>!" (use an f-string)."""
    ...


def fizzbuzz(n):
    """Return "Fizz" if n divides by 3, "Buzz" if by 5, "FizzBuzz" if both, else str(n)."""
    ...


def even_squares(numbers):
    """Return squares of the even numbers (use a list comprehension)."""
    ...


def word_count(text):
    """Return {word: count}, ignoring case."""
    ...


def safe_divide(a, b):
    """Return a / b, or None when b is 0 (use try/except)."""
    ...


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
