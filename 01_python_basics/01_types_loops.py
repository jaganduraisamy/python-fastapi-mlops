"""Variables, strings, if, loops.

    age = 30                      # int; also float, str, bool, None
    f"I am {age}"                 # f-string
    "a b".split()                 # ['a', 'b']
    "Hi".lower(), "hi"[::-1]      # 'hi', 'ih' (slicing; -1 step reverses)

    if age > 18:
        ...
    elif age == 18:
        ...
    else:
        ...

    for i in range(1, 4):         # 1, 2, 3
        ...
    while age > 0:
        age -= 1
"""


def is_palindrome(text):
    """True if text reads the same backwards, ignoring case and spaces."""
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def sum_up_to(n):
    """Return 1 + 2 + ... + n using a for loop."""
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def grade(score):
    """90+ "A", 75+ "B", 50+ "C", else "F"."""
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 50:
        return "C"
    else:
        return "F"


def count_vowels(text):
    """Count a, e, i, o, u in text, ignoring case."""
    count = 0
    for ch in text.lower():
        # print("Chart => " +ch)
        if ch in "aeiou":
            # print("Vowel => " +ch)
            count += 1
    return count


def check():
    assert is_palindrome("Never odd or even") is True;
    assert is_palindrome("python") is False
    assert sum_up_to(10) == 55
    assert sum_up_to(0) == 0
    assert [grade(s) for s in (95, 90, 80, 50, 10)] == ["A", "A", "B", "C", "F"]
    assert count_vowels("Apple Orange") == 5
    print("All passed")


if __name__ == "__main__":
    check()
