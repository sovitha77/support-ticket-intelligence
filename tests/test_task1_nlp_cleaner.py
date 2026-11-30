
import unittest

from task1_nlp_cleaner import clean_tickets, preprocess_text


class TestTicketCleaner(unittest.TestCase):
    def test_remove_duplicate_tickets(self):
        tickets = [
            {"ticket_id": "T1", "query": "Internet not working"},
            {"ticket_id": "T1", "query": "WiFi not working"}
        ]

        result = clean_tickets(tickets)
        self.assertEqual(len(result), 1)

    def test_remove_empty_queries(self):
        tickets = [
            {"ticket_id": "T1", "query": ""},
            {"ticket_id": "T2", "query": "   "},
            {"ticket_id": "T3", "query": "Password reset"}
        ]

        result = clean_tickets(tickets)
        self.assertEqual(len(result), 1)

    def test_remove_html_tags(self):
        tickets = [
            {"ticket_id": "T1", "query": "<b>Password</b> reset"}
        ]

        result = clean_tickets(tickets)
        self.assertEqual(result[0]["query"], "Password reset")

    def test_lowercase_and_remove_stopwords(self):
        result = preprocess_text("The PASSWORD is not working")
        self.assertEqual(result, ["password", "not", "working"])


if __name__ == "__main__":
    unittest.main()
