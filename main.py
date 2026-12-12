import os

LINE = "It works on my machine because it's the only one with localhost hardcoded, DEMO_MODE=please in .env, Tuesday's cache, and me not double-clicking in front of the CEO at 3 a.m."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
print(len(LINE))
