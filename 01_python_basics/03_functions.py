"""Functions and imports.

    def power(base, exp=2):       # exp has a default
        return base ** exp
    power(exp=3, base=2)          # keyword arguments

    def show(*args, **kwargs):    # args is a tuple, kwargs is a dict
        ...

    sorted(words, key=len)        # a function passed as a value
    sorted(items, key=lambda x: x["age"])

    from textutils import shout   # textutils.py in the same folder

Task: write `shout` in textutils.py first.
"""

from textutils import shout


def total(*numbers):
    """Return the sum of any number of arguments."""
    return sum(numbers)


def build_user(name, **extra):
    """build_user("Sam", age=3) returns {"name": "Sam", "age": 3}."""
    return {"name": name, **extra}


def oldest(people):
    """Return the name of the oldest person. Use max() with key=."""
    return max(people, key=lambda p: p["age"])["name"]


def add_item(item, basket=None):
    """Append item to basket and return it. New list when basket is None.

    Why not `basket=[]`? Try it and see what the second call returns.
    """
    if basket is None:
        basket = []
    basket.append(item)
    return basket


def check():
    assert shout("hi") == "HI!"
    assert total(1, 2, 3) == 6
    assert total() == 0
    assert build_user("Sam", age=3) == {"name": "Sam", "age": 3}
    assert oldest([{"name": "A", "age": 20}, {"name": "B", "age": 40}]) == "B"
    assert add_item("a") == ["a"]
    assert add_item("b") == ["b"]
    assert add_item("b", ["a"]) == ["a", "b"]
    print("All passed")


if __name__ == "__main__":
    check()
