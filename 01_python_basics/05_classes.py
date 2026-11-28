"""Classes, inheritance, type hints, decorators.

    class Dog:
        def __init__(self, name: str) -> None:   # runs on Dog("Rex")
            self.name = name

        def speak(self) -> str:
            return "Woof"

    class Puppy(Dog):                            # inherits from Dog
        def speak(self) -> str:                  # overrides
            return "Yip"

    super().__init__(name)                       # call the parent

Type hints (name: str) document types; Python does not enforce them.
FastAPI does read them, to validate requests.

A decorator wraps a function. FastAPI uses them for routes:

    @app.get("/items")       # registers the function below for GET /items
    def list_items(): ...
"""


class Task:
    """Task("learn") has .title and .done (False at start). complete() sets done."""

    def __init__(self, title: str) -> None:
        self.title = title
        self.done = False

    def complete(self) -> None:
        self.done = True

    def label(self) -> str:
        """Return "[x] title" when done, else "[ ] title"."""
        mark = "x" if self.done else " "
        return f"[{mark}] {self.title}"


class UrgentTask(Task):
    """Same as Task, but label() starts with "! ". Reuse super().label()."""

    def label(self) -> str:
        return "! " + super().label()


def check():
    task = Task("learn")
    assert task.title == "learn" and task.done is False
    assert task.label() == "[ ] learn"
    task.complete()
    assert task.label() == "[x] learn"
    assert UrgentTask("deploy").label() == "! [ ] deploy"
    print("All passed")


if __name__ == "__main__":
    check()
