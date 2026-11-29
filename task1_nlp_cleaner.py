
import json
import re
from collections import Counter


STOP_WORDS = {
    "the", "is", "on", "and", "do", "i", "my", "to",
    "from", "or", "can", "how", "what", "after", "a",
    "in", "of", "it", "for", "are", 
}


def clean_tickets(tickets):
    cleaned_tickets = []
    seen_ids = set()

    for ticket in tickets:
        ticket_id = ticket.get("ticket_id")
        query = ticket.get("query")

        if not isinstance(query, str) or not query.strip():
            continue

        if ticket_id in seen_ids:
            continue

        query = re.sub(r"<[^>]*>", "", query)
        query = query.strip()

        if not query:
            continue

        cleaned_ticket = ticket.copy()
        cleaned_ticket["query"] = query

        cleaned_tickets.append(cleaned_ticket)
        seen_ids.add(ticket_id)

    return cleaned_tickets


def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    words = text.split()

    tokens = [
        word for word in words
        if word not in STOP_WORDS
    ]

    return tokens


def analyze_tickets(cleaned_tickets):
    category_counts = Counter()
    all_keywords = []

    for ticket in cleaned_tickets:
        category_counts[ticket["category"]] += 1

        tokens = preprocess_text(ticket["query"])
        ticket["tokens"] = tokens

        all_keywords.extend(tokens)

    print("Category Counts:")
    print(dict(category_counts))

    print("\nTop 5 Keywords:")
    print(Counter(all_keywords).most_common(5))

    with open("data/cleaned_tickets.json", "w", encoding="utf-8") as file:
        json.dump(cleaned_tickets, file, indent=4)

    print("\nCleaned tickets saved successfully!")


def main():
    with open("data/support_tickets.json", "r", encoding="utf-8") as file:
        tickets = json.load(file)

    cleaned_tickets = clean_tickets(tickets)

    print("Total valid tickets:", len(cleaned_tickets))

    analyze_tickets(cleaned_tickets)


if __name__ == "__main__":
    main()
