import requests
from bs4 import BeautifulSoup

def parse_ahmia(html):
    soup = BeautifulSoup(html, "html.parser")
    results = []

    items = soup.find_all("li", class_="result")

    for item in items:
        title = item.find("h4").get_text(strip=True) if item.find("h4") else ""
        link_tag = item.find("a", href=True)
        link = f"https://ahmia.fi{link_tag['href']}" if link_tag else None
        desc = item.find("p").get_text(strip=True) if item.find("p") else ""
        cite = item.find("cite").get_text(strip=True) if item.find("cite") else ""

        results.append({
            "title": title,
            "description": desc,
            "source_link": link,
            "cite": cite
        })

    return results

def extract_onions(html):
    soup = BeautifulSoup(html, "html.parser")
    links = []

    for a in soup.find_all("a", href=True):
        if ".onion" in a["href"]:
            link = a["href"]
            if link.startswith("//"):
                link = "http:" + link
            if link.startswith("http") is False:
                link = "http://" + link
            links.append(link)

    return list(set(links))

def search_ahmia_service(query: str):
    try:
        url = f"https://ahmia.fi/search/?q={query}"
        res = requests.get(url, timeout=10)
        res.raise_for_status()

        data = parse_ahmia(res.text)

        # extract onion links from each result page
        final = []
        for item in data:
            try:
                if item["source_link"]:
                    page = requests.get(item["source_link"], timeout=10)
                    onions = extract_onions(page.text)
                else:
                    onions = []
            except:
                onions = []

            final.append({
                **item,
                "onion_links": onions
            })

        return {"success": True, "data": final}

    except Exception as e:
        return {"success": False, "error": str(e)}
