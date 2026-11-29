"""SQL basics. Replace each "" with one query.

    SELECT title FROM posts WHERE views > 10 ORDER BY views DESC LIMIT 5
    INSERT INTO posts (title, views) VALUES ('Hi', 0)
    UPDATE posts SET views = 1 WHERE id = 2
    DELETE FROM posts WHERE id = 2
    SELECT COUNT(*) FROM posts WHERE title LIKE 'A%'

Use ? for values that come from users:  WHERE id = ?
"""

import sqlite3

# 1. All titles, most viewed first.
TITLES_BY_VIEWS = "SELECT title FROM posts ORDER BY views DESC"

# 2. Titles with more than 10 views, in id order.
POPULAR = "SELECT title FROM posts WHERE views > 10 ORDER BY id"

# 3. Add a post titled "Docker" with 0 views.
INSERT = "INSERT INTO posts (title, views) VALUES ('Docker', 0)"

# 4. Set views to 100 for the post whose id is given by ?.
UPDATE = "UPDATE posts SET views = 100 WHERE id = ?"

# 5. Delete posts with 0 views.
DELETE = "DELETE FROM posts WHERE views = 0"


def check():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE posts (id INTEGER PRIMARY KEY, title TEXT, views INTEGER)")
    db.executemany(
        "INSERT INTO posts (title, views) VALUES (?, ?)",
        [("SQL", 5), ("Python", 50), ("API", 20)],
    )

    def titles(query):
        assert query, "Query is still empty"
        return [row[0] for row in db.execute(query)]

    def run(query, *values):
        assert query, "Query is still empty"
        db.execute(query, values)

    assert titles(TITLES_BY_VIEWS) == ["Python", "API", "SQL"]
    assert titles(POPULAR) == ["Python", "API"]
    run(INSERT)
    assert db.execute("SELECT views FROM posts WHERE title = 'Docker'").fetchone() == (0,)
    run(UPDATE, 1)
    assert db.execute("SELECT id FROM posts WHERE views = 100").fetchall() == [(1,)]
    run(DELETE)
    assert titles("SELECT title FROM posts ORDER BY id") == ["SQL", "Python", "API"]
    print("All passed")


if __name__ == "__main__":
    check()
