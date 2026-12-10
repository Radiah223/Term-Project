import requests
from bs4 import BeautifulSoup

url = "https://vibecod.ing/glossary"

response = requests.get(url, timeout=30)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

terms = set()

for link in soup.select('a[href^="/glossary/"]'):
    term = link.get_text(" ", strip=True)

    if term:
        terms.add(term)

terms = sorted(terms, key=str.casefold)

with open("glossary_terms.txt", "w", encoding="utf-8") as f:
    for term in terms:
        f.write(term + "\n")

print(f"Saved {len(terms)} terms to vibe_terms.txt")