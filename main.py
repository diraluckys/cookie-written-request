import os

TEXT = "It spelled 'eat me' in loose crumbs, and I was raised never to ignore a written request."
assert 1 <= len(TEXT) <= 120 and "\n" not in TEXT
# Gate: one line, excuse first, crumbs spelling the request as the concrete detail.
# Construction notes:
# - The excuse pretends the cookie asked first, so the eater is blameless.
# - Loose crumbs are the evidence, already destroyed by the act itself.
# - "I was raised" borrows a parent's voice to defend a petty crime.
# - A written request sounds formal, which clashes with a Christmas cookie.
# - No brands, no links, plain words a kid could repeat at the table.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
