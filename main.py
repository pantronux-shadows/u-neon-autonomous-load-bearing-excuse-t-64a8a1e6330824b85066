import os

LINE = "The hardcoded queue address I swore was temporary is now the only thing that knows where production lives. Pull it and every retry goes to localhost."

out = "/output"
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
