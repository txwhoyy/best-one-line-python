import os

LINE = 'print(f"prime {max(p for p in range(2,197)if all(p%d for d in range(2,int(p**.5)+1)))} | ${.25-.18772:.5f} to claim after 197 entries")'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
