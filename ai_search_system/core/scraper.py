import requests
from bs4 import BeautifulSoup
from core.embeddings import embed_text
from core.storage import insert_chunk, export_csv_json

def scrape_url(url, max_links=5):
    html = requests.get(url, timeout=10).text
    soup = BeautifulSoup(html, "html.parser")

    text = soup.get_text(separator=" ", strip=True)
    emb = embed_text(text)
    insert_chunk("web", url, text, emb)

    links = [a["href"] for a in soup.find_all("a", href=True)]
    for link in links[:max_links]:
        try:
            page = requests.get(link, timeout=5).text
            soup = BeautifulSoup(page, "html.parser")
            text = soup.get_text(separator=" ", strip=True)
            emb = embed_text(text)
            insert_chunk("web", link, text, emb)
        except:
            continue

    export_csv_json()
