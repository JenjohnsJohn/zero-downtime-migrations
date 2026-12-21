def backfill(db, size):
    if type(size) != int or size < 1:
        raise ValueError("positive batch size required")
    with db:
        return db.execute("""
            UPDATE items SET title = label
            WHERE id IN (SELECT id FROM items WHERE title IS NULL ORDER BY id LIMIT ?)
        """, (size,)).rowcount
