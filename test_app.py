
import unittest
from unittest.mock import patch

import app as app_module


class TestReadingListAPI(unittest.TestCase):

    def setUp(self):
        self.books_patch = patch.object(app_module, "books", [])
        self.books_patch.start()

        self.save_patch = patch.object(app_module, "save_books")
        self.save_patch.start()

        self.client = app_module.app.test_client()

    def tearDown(self):
        self.books_patch.stop()
        self.save_patch.stop()

    def test_get_all_books(self):
        response = self.client.get("/books")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), [])

    def test_add_book(self):
        response = self.client.post(
            "/books",
            json={
                "title": "Atomic Habits",
                "author": "James Clear"
            }
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.get_json()["title"], "Atomic Habits")
        self.assertEqual(response.get_json()["status"], "to-read")

    def test_missing_title(self):
        response = self.client.post(
            "/books",
            json={
                "author": "James Clear"
            }
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.get_json()["error"],
            "title is required"
        )

    def test_unknown_book(self):
        response = self.client.get("/books/999")

        self.assertEqual(response.status_code, 404)

    def test_delete_book(self):
        app_module.books.append({
            "id": 1,
            "title": "Atomic Habits",
            "author": "James Clear",
            "status": "to-read"
        })

        response = self.client.delete("/books/1")

        self.assertEqual(response.status_code, 204)
        self.assertEqual(len(app_module.books), 0)


if __name__ == "__main__":
    unittest.main()
