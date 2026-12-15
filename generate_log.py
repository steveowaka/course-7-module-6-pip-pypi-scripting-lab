
from datetime import datetime
from pathlib import Path
import requests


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


def generate_log():
    """Generate a log summary."""
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    filename = output_dir / f"log_{datetime.now():%Y%m%d}.txt"

    log_data = [
        "Automation script executed",
        "API data retrieval completed",
        "Post saved successfully"
    ]

    with open(filename, "w") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")


def main():
    post = fetch_data()

    if post is not None:
        save_data(post)
        generate_log()
    else:
        print("Automation failed. No data was saved.")


if __name__ == "__main__":
    main()
