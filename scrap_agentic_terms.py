import requests
from bs4 import BeautifulSoup

url = "https://openplanr.dev/learn/agentic-engineering/glossary"

response = requests.get(url, timeout=30)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# Find the g-list div by class or ID
g_list = soup.find("dl", class_="g-list") or soup.find("dl", id="g-list")
print(g_list)

if g_list:
    # Extract IDs from all nested div elements that have an ID
    div_ids = [
        div["id"].removeprefix("term-").replace("-", " ") #removing the term prefix and dashes
        for div in g_list.find_all("div", id=True)
    ]

    for div_id in div_ids:
        print(div_id)

    print(f"Total IDs: {len(div_ids)}")
else:
    print("g-list div not found.")

with open("agentic_terms.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(div_ids))