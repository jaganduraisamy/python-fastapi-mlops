"""Exceptions, files, JSON.

    try:
        int("abc")
    except ValueError as error:
        ...
    raise ValueError("bad input")

    with open("a.txt", "w") as f:     # closes the file for you
        f.write("hi")

    import json
    json.dump(data, f)                # write to file
    json.load(f)                      # read from file

    from pathlib import Path
    Path("a.txt").exists()
"""

import json
import tempfile
from pathlib import Path


def to_int(text, default=0):
    """Return int(text), or default if text is not a number."""
    try:
        return int(text)
    except ValueError:
        return default


def withdraw(balance, amount):
    """Return balance - amount. Raise ValueError if amount > balance."""
    if amount > balance:
        raise ValueError("insufficient funds")
    return balance - amount


def save_todos(path, todos):
    """Write the list to path as JSON."""
    with open(path, "w") as f:
        json.dump(todos, f)


def load_todos(path):
    """Return the list stored at path, or [] if the file does not exist."""
    if not Path(path).exists():
        return []
    with open(path) as f:
        return json.load(f)


def check():
    assert to_int("42") == 42
    assert to_int("abc", -1) == -1
    assert withdraw(100, 30) == 70
    try:
        withdraw(10, 20)
    except ValueError:
        pass
    else:
        raise AssertionError("withdraw(10, 20) must raise ValueError")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "todos.json"
        assert load_todos(path) == []
        save_todos(path, ["learn", "build"])
        assert json.loads(path.read_text()) == ["learn", "build"]
        assert load_todos(path) == ["learn", "build"]
    print("All passed")


if __name__ == "__main__":
    check()
