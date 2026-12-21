import unittest
import app


class Tests(unittest.TestCase):
    def test_resume(self):
        import sqlite3
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        db.execute("CREATE TABLE items(id INTEGER PRIMARY KEY,label TEXT NOT NULL,title TEXT)")
        db.executemany("INSERT INTO items VALUES(?,?,?)", [(1,"a",None),(2,"b","B"),(3,"c",None)])
        self.assertEqual(app.backfill(db,1),1)
        self.assertEqual(db.execute("SELECT label FROM items WHERE id=3").fetchone(), ("c",))
        self.assertEqual(app.backfill(db,5),1)
        self.assertEqual(app.backfill(db,5),0)
        self.assertEqual(db.execute("SELECT title FROM items ORDER BY id").fetchall(), [("a",),("B",),("c",)])
