
from pathlib import Path
import requests

from lib.generate_log import generate_log


def fetch_data():
    """Fetch a post from a public API."""

    url = "https://jsonplaceholder.typicode.com/posts/1"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print(f"Error fetching data: {error}")
        return None


def save_data(post):
    """Save the fetched post into a text file."""

    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    filename = output_dir / "post.txt"

    with open(filename, "w") as file:
        file.write(f"Title: {post['title']}\n")
        file.write(f"Body: {post['body']}\n")

    print(f"Post saved to {filename}")


def main():
    post = fetch_data()

    if post is not None:
        save_data(post)

        log_data = [
            "Automation script executed",
            "API data retrieval completed",
            "Post saved successfully"
        ]

        generate_log(log_data)

    else:
        print("Automation failed. No data was saved.")


if __name__ == "__main__":
    main()
