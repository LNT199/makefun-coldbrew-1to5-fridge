import os

entry = (
    "100g sea-salt-coarse coffee + 500g cold water (1:5) in jar. "
    "Stir 10s, lid, fridge 16h. "
    "Strain via rinsed paper, never squeeze. "
    "Mix 60g + 120g cold water; 0.3g salt, no bitterness."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)

print(entry)
