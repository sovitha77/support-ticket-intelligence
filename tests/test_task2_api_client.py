
import unittest

from task2_api_client import transform_posts, fallback_documents


class TestAPIClient(unittest.TestCase):
    def test_transform_posts(self):
        posts = [
            {
                "id": 1,
                "title": "Test Title",
                "body": "Python is easy to learn"
            }
        ]

        result = transform_posts(posts)
        self.assertEqual(result[0]["doc_id"], 1)
        self.assertEqual(result[0]["title"], "Test Title")
        self.assertEqual(result[0]["word_count"], 5)


    def test_fallback_documents(self):
        result = fallback_documents()
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["title"], "IT Support")


if __name__ == "__main__":
    unittest.main()
