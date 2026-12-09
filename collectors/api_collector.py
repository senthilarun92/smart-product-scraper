import requests

API_URL = "https://jsonplaceholder.typicode.com/posts"


def scrape_api_data():
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    posts = response.json()

    cleaned_posts = []

    for post in posts:
        cleaned_posts.append({
            "post_id": post["id"],
            "user_id": post["userId"],
            "title": post["title"],
            "body": post["body"]
        })

    return cleaned_posts


if __name__ == "__main__":
    data = scrape_api_data()

    print("Total API records:", len(data))
    print("First record:", data[0])
