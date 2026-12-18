from pathlib import Path
# fridge midnight entry
Path('/output').mkdir(parents=True, exist_ok=True)
Path('/output/entry.txt').write_text("At midnight I open for you like a theatre curtain, and the leftover cake takes a bow.\n")
