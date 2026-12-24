import json, urllib.request, xml.etree.ElementTree as ET

FEEDS = {
    "UN News": "https://news.un.org/feed/subscribe/en/news/all/rss.xml",
    "NASA": "https://www.nasa.gov/news-release/feed/",
}

items = []
for source, url in FEEDS.items():
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "KNOW starter"})
        root = ET.fromstring(urllib.request.urlopen(req, timeout=30).read())
        for item in root.findall("./channel/item")[:10]:
            items.append({"title": item.findtext("title", ""), "link": item.findtext("link", ""), "source": source})
    except Exception as error:
        print(source, "failed:", error)

if not items:
    raise SystemExit("No news fetched, keeping the old site")
with open("_site/news.json", "w") as f:
    json.dump(items, f)
print(len(items), "headlines")
