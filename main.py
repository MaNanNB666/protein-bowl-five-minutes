LINE = 'Whisk 200g Greek yogurt with a scoop of whey, fold in frozen blueberries and crushed walnuts, then drizzle honey and chill two minutes for a cheesecake-thick protein bowl.'

print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
