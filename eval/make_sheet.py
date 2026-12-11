import csv
import os
import sys

sys.path.insert(0, "backend")
from dotenv import load_dotenv

load_dotenv()
from main import fetch_page
from ranker import rerank

QUERIES = [
    "a dog running on the beach",
    "red car at night",
    "person riding a bicycle in the rain",
    "a bowl of fresh fruit",
    "snow covered mountain at sunrise",
    "children playing in a park",
    "a cat sleeping on a sofa",
    "city skyline at sunset",
    "a woman reading a book",
    "a plate of pasta",
]

os.makedirs("eval", exist_ok=True)
rows = []
for q in QUERIES:
    items = fetch_page(q, 1, {}) + fetch_page(q, 2, {})
    basic = items[:5]
    ai = rerank(q, items)[:5]
    for mode, lst in (("basic", basic), ("ai", ai)):
        for rank, it in enumerate(lst, 1):
            rows.append([q, mode, rank, it["title"], it["source_page"], ""])

with open("eval/sheet.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["query", "mode", "rank", "title", "link", "relevant"])
    w.writerows(rows)
print("Wrote eval/sheet.csv with", len(rows), "rows")