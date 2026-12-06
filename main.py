import os

TEXT = "The AWS key lived in the example env file for two years, and when the new hire found it, our entire security policy turned out to be a gitignore line and a Slack message that just says 'oops'."

# The entry must be one sentence of 1 to 199 characters, with no trailing
# newline, so refuse to write anything that breaks that shape.
if not 1 <= len(TEXT) <= 199:
    raise ValueError("entry must be 1 to 199 characters, got %d" % len(TEXT))
if TEXT.count(".") != 1 or not TEXT.endswith("."):
    raise ValueError("entry must be exactly one sentence")

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Read back and confirm the file holds exactly the entry text.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != TEXT:
        raise ValueError("entry.txt does not match the entry text")

if __name__ == "__main__":
    main()
