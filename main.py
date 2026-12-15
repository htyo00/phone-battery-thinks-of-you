import os

LINE = "3%. You spent my last hour watching a stranger organise a fridge, then opened Maps like I'd been saving myself for this."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
