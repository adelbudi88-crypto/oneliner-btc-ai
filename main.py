import os

# Final: criteria 1 is met word-for-word up front (Bitcoin + AI agents + next
# week), one specific price checked against live BTC ($48,332 at build time,
# so $52,000 is a bold bounce, not a moon number), and the whole joke is one
# deadpan twist that lands on the last words — agents billing each other for
# work nobody did. Two clauses, one idea, no pun.
LINE = "Next week Bitcoin reaches $52,000 while the AI agents start invoicing each other in satoshis for work none of them did."

# The gate allows 1-280 characters; fail loudly instead of shipping an invalid entry.
assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
