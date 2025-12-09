import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed

from utils.tor import get_tor_session
from utils.scoring import calculate_risk

def fetch_onion(url, session):
    try:
        r = session.get(url, timeout=15)
        r.raise_for_status()

        soup = BeautifulSoup(r.text, "html.parser")
        text = soup.get_text(" ", strip=True)
        title = soup.find("title").get_text(strip=True) if soup.find("title") else ""

        snippet = (text[:500] + "...") if len(text) > 500 else text

        risk, words = calculate_risk(text)

        return {
            "url": url,
            "title": title,
            "snippet": snippet,
            "risk": risk,
            "keywords": words,
            "success": True
        }

    except Exception as e:
        return {"url": url, "error": str(e), "success": False}

def deep_search_service(onion_links, limit=10):
    if not onion_links:
        return {"success": False, "error": "No onion links provided"}

    onion_links = onion_links[:limit]

    session = get_tor_session()

    results = []
    with ThreadPoolExecutor(max_workers=5) as ex:
        tasks = {ex.submit(fetch_onion, link, session): link for link in onion_links}

        for t in as_completed(tasks):
            results.append(t.result())

    results.sort(key=lambda x: x.get("risk", 0), reverse=True)

    return {"success": True, "count": len(results), "results": results}
