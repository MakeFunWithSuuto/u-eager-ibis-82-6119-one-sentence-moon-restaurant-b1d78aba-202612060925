import os

REVIEW = (
    "Two stars: the view is unbeatable and nobody talks over you, but after a "
    "three-day drive I was served grey dust by a waiter who turned out to be a "
    "flag, and the bill was somehow just the parking."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(REVIEW)
