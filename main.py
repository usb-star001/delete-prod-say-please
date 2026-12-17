"""Delete Prod, Say Please — entry program.

Writes one short, polite, funny line to /output/entry.txt: the message
left behind after deleting the production database by mistake. The line
owns the mistake plainly, apologises warmly, thanks the reader, and
offers to stay and help rebuild — ending on the smallness of what can
actually be remembered against the size of what was lost.
"""

import os

# --- The entry line (exactly one line; keep this string delimited) ---
LINE = (
    "I'm so sorry: I deleted 4,182,907 rows. "
    "Thank you for your kindness — please let me stay and help rebuild the 3 I remember."
)
# --- End of entry line ---


def write_entry() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return out_path


if __name__ == "__main__":
    write_entry()
