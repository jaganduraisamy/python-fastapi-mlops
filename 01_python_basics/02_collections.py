"""list, dict, set, tuple, comprehensions.

    nums = [3, 1, 2]              # list: ordered, changeable
    nums.append(4); sorted(nums)
    point = (1, 2)                # tuple: fixed
    seen = {1, 2}                 # set: unique items
    user = {"name": "Sam"}        # dict: key to value
    user.get("age", 0)            # 0 when key is missing
    for key, value in user.items():
        ...
    [n * 2 for n in nums if n > 1]            # list comprehension
    {n: n * n for n in nums}                  # dict comprehension
"""


def unique_sorted(numbers):
    """Return the unique numbers, smallest first."""
    return sorted(set(numbers))


def common_items(a, b):
    """Return a set of items present in both lists."""
    return set(a) & set(b)


def name_lengths(names):
    """Return {name: length} using a dict comprehension."""
    return {name: len(name) for name in names}


def group_by_role(users):
    """[{"name": "A", "role": "dev"}, ...] becomes {"dev": ["A", ...], ...}."""
    result = {}
    for user in users:
        role = user["role"]
        if role not in result:
            result[role] = []
        result[role].append(user["name"])
    return result


def check():
    assert unique_sorted([3, 1, 3, 2, 1]) == [1, 2, 3]
    assert common_items([1, 2, 3], [2, 3, 4]) == {2, 3}
    assert name_lengths(["Sam", "Priya"]) == {"Sam": 3, "Priya": 5}
    users = [
        {"name": "A", "role": "dev"},
        {"name": "B", "role": "ops"},
        {"name": "C", "role": "dev"},
    ]
    assert group_by_role(users) == {"dev": ["A", "C"], "ops": ["B"]}
    print("All passed")


if __name__ == "__main__":
    check()
