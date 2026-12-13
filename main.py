import os
line = "The 400 lines aren't for hello world; they're so future-me can switch it off in production without scheduling a meeting."
with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt"), "w") as f:
    f.write(line + "\n")
