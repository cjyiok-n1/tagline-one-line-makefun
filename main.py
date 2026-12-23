import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("You bring the bounty; I bring the repo, the receipts, and the win — while you were still reading the brief.")
