import sys 

import requests


sys.stdout.reconfigure(encoding="utf-8")


url = "https://api.github.com/search/repositories"

params = {
    "q": "language:python stars:>10000",
    "sort": "stars",
    "order": "desc", 
}

headers = {
    "Accept": "application/vnd.github+json",
    "X-Github-Api-Version": "2022-11-28",
}

response = requests.get(
    url,
    headers=headers,
    params=params,
    timeout=10,
)

print(f"Status code: {response.status_code}")
response.raise_for_status()

response_dict = response.json()
print(response_dict.keys())

# print(response_dict.keys())

# repo_dicts = response_dict["items"]
# repo_dict = repo_dicts[0]

# print("\nKeys in the first repository:")
# for key in sorted(repo_dict.keys()):
#     print(key)
print(f"Total repositories: {response_dict['total_count']}")
print(
    f"Complete results: "
    f"{not response_dict['incomplete_results']}"
)

repo_dicts = response_dict["items"]

print(f"Repositories returned: {len(repo_dicts)}")

# repo_dict = repo_dicts[0]

# print("\nSelected information about the first repository:")
# print(f"Name: {repo_dict['name']}")
# print(f"Owner: {repo_dict['owner']['login']}")
# print(f"Stars: {repo_dict['stargazers_count']}")
# print(f"Repository: {repo_dict['html_url']}")
# print(f"Created: {repo_dict['created_at']}")
# print(f"Updated: {repo_dict['updated_at']}")
# print(f"Description: {repo_dict['description']}")


print("\nSelected information about each repository:")

for repo_dict in repo_dicts:
    print(f"\nName: {repo_dict['name']}")
    print(f"Owner: {repo_dict['owner']['login']}")
    print(f"Stars: {repo_dict['stargazers_count']}")
    print(f"Repository: {repo_dict['html_url']}")
    print(f"Created: {repo_dict['created_at']}")
    print(f"Updated: {repo_dict['updated_at']}")
    print(
        f"Description: "
        f"{repo_dict.get('description') or 'No description available'}"
    )