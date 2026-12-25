import os

LINE = "I resolved to reach inbox zero on Jan 1; by 00:07 I dragged 4,000 unread emails into a folder called \"Inbox Zero\", which my lawyer confirms counts."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
