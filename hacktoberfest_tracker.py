import requests
from datetime import datetime

def get_hacktoberfest_prs(username):
    print(f"\n🔍 Fetching Hacktoberfest PRs for user: {username}\n")
    url = f"https://api.github.com/search/issues?q=author:{username}+type:pr+created:2025-10-01..2025-10-31"
    response = requests.get(url)

    if response.status_code != 200:
        print("❌ Error fetching data from GitHub API!")
        return []

    data = response.json()
    prs = data.get("items", [])
    return prs

def show_results(prs):
    if not prs:
        print("😢 No Pull Requests found for Hacktoberfest 2025.")
        return

    print(f"✅ Found {len(prs)} Pull Requests!\n")
    for pr in prs:
        title = pr["title"]
        repo = pr["repository_url"].split('/')[-1]
        url = pr["html_url"]
        state = pr["state"]
        print(f"📦 Repo: {repo}")
        print(f"📝 Title: {title}")
        print(f"📁 Status: {state}")
        print(f"🔗 URL: {url}")
        print("-" * 50)

    print(f"\n🎉 Total Hacktoberfest Contributions: {len(prs)}")

if __name__ == "__main__":
    print("🎃 Welcome to Hacktoberfest Tracker 2025 by Omkar Zanje 🎃")
    username = input("👉 Enter your GitHub username: ").strip()
    prs = get_hacktoberfest_prs(username)
    show_results(prs)
