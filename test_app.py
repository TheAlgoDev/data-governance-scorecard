import unittest

import app


class ExampleTests(unittest.TestCase):
    def test_example(self):
        import tempfile

        day = app.date(2026, 1, 15)
        report = app.score(app.Path("assets.csv"), day)
        self.assertEqual(report, dict(owned_pct=50, fresh_pct=50, complete_pct=62,
                                      review_columns=["email"]))
        with tempfile.TemporaryDirectory() as folder:
            path = app.Path(folder) / "sample.db"
            db = app.sqlite3.connect(path)
            db.execute("CREATE TABLE assets (owner, updated)")
            db.commit()
            with self.assertRaises(ValueError):
                app.score(path, day)
            db.execute("INSERT INTO assets VALUES ('Ops', '2026-01-16')")
            db.commit()
            db.close()
            self.assertEqual(app.score(path, day)["fresh_pct"], 0)
