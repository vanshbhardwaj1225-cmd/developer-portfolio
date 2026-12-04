import json
import urllib.error
import urllib.request

USERNAME = "vanshbhardwaj1225-cmd"
URL = f"https://api.github.com/users/{USERNAME}"


def fetch_profile(url: str) -> dict:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "VanshBhardwaj-Capstone-Script"},
    )
    with urllib.request.urlopen(req, timeout=10) as response:
        return json.loads(response.read().decode("utf-8"))


def main() -> None:
    try:
        data = fetch_profile(URL)
        summary = {
            "login": data.get("login"),
            "name": data.get("name"),
            "public_repos": data.get("public_repos"),
            "followers": data.get("followers"),
            "profile_url": data.get("html_url"),
        }
        print(json.dumps(summary, indent=2))
    except urllib.error.URLError as exc:
        print(f"API request failed: {exc}")


if __name__ == "__main__":
    main()
