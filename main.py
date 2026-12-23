import os

# An empty mug at 3 PM has one worry worse than being empty:
# the water cooler has started calling it a vase, and names stick.
LINE = "3 PM. The water cooler just called me a vase. Refill me before it sticks."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
