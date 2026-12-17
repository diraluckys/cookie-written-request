import os

TEXT = "It spelled 'eat me' in loose crumbs, and I was raised never to ignore a written request."
assert 1 <= len(TEXT) <= 120 and "\n" not in TEXT
# Gate: one line, excuse first, crumbs spelling the request as the concrete detail.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
