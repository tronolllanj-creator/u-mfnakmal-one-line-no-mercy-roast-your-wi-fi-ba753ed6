# One-line Wi-Fi roast entry: writes the winning roast to /output/entry.txt
import os

line = "My router lies with the confidence of a cheating ex, giving me four full bars of pure, uninterrupted nothingness."

assert 1 <= len(line) <= 180

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

output_path = os.path.join(output_dir, "entry.txt")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(line + "\n")
