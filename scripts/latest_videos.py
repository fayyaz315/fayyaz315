"""Fill the 'Latest videos' block of README.md from the channel's public YouTube RSS feed (no API key)."""
import re
import urllib.request
import xml.etree.ElementTree as ET

FEED = "https://www.youtube.com/feeds/videos.xml?channel_id=UCXIHqNAZl1u2mDpO9WcXZ5g"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
root = ET.fromstring(urllib.request.urlopen(urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())
rows = []
for e in root.findall("a:entry", NS):
    vid, title = e.find("yt:videoId", NS).text, e.find("a:title", NS).text
    link = e.find("a:link", NS).get("href")
    if "/shorts/" in link:  # tutorials here; Shorts are linked from each tutorial
        continue
    rows.append(f'<a href="https://youtu.be/{vid}"><img src="https://i.ytimg.com/vi/{vid}/mqdefault.jpg" width="240" alt="{title}"></a><br><sub>{title}</sub>')
    if len(rows) == 6:
        break
cells = "".join(f"<td valign=\"top\" width=\"33%\">{r}</td>" + ("</tr><tr>" if i % 3 == 2 and i < len(rows) - 1 else "") for i, r in enumerate(rows))
block = f"<!-- videos:start -->\n<table><tr>{cells}</tr></table>\n<!-- videos:end -->"
text = open("README.md", encoding="utf-8").read()
open("README.md", "w", encoding="utf-8").write(re.sub(r"<!-- videos:start -->.*?<!-- videos:end -->", lambda m: block, text, flags=re.S))
