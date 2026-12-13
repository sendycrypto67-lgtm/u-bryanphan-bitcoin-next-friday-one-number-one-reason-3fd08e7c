import os

LINE = "Bitcoin prints $48,150 Friday, Dec 18: quarterly Deribit expiry settles 08:00 UTC that day, and dealer gamma hedging pins spot to the $48,000 max-pain strike."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
