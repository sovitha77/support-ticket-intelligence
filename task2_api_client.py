import requests
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def fetch_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    try:
        logging.info("Starting API request...")

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        posts = response.json()[:5]

        logging.info("API request successful.")

        return posts

    except requests.exceptions.Timeout:
        logging.error("API request timed out.")

    except requests.exceptions.ConnectionError:
        logging.error("Connection error occurred.")

    except requests.exceptions.RequestException as error:
        logging.error(f"API request failed: {error}")

    return None

def transform_posts(posts):
    documents = []

    for post in posts:
        document = {
            "doc_id": post["id"],
            "title": post["title"].strip(),
            "content": post["body"].replace("\n", " ").strip(),
            "word_count": len(post["body"].split())
        }

        documents.append(document)

    return documents

def fallback_documents():
    logging.warning("Using fallback documents.")

    return [
        {
            "doc_id": 1,
            "title": "IT Support",
            "content": "Contact IT support for technical issues.",
            "word_count": 7
        },
        {
            "doc_id": 2,
            "title": "HR Policy",
            "content": "Employees can contact HR for company policies.",
            "word_count": 8
        }
    ]

def main():
    posts = fetch_posts()

    if posts:
        documents = transform_posts(posts)
    else:
        documents = fallback_documents()

    print("\nFetched Documents:")
    for document in documents:
        print(document)


if __name__ == "__main__":
    main()