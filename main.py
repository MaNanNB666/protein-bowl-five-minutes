LINE = (
    "In 5 minutes, whisk 200g Greek yogurt + 30g whey (~46g protein), "
    "fold in 80g frozen blueberries, 15g crushed walnuts, finish with honey."
)

assert len(LINE) < 140, len(LINE)
print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
