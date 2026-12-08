"""ASCII Bar Chart - draw horizontal bar charts from label:value pairs."""
import argparse, sys

def chart(pairs, width=40, vertical=False):
    if not pairs:
        return "No data."
    max_val = max(v for _, v in pairs)
    max_label = max(len(l) for l, _ in pairs)
    if not vertical:
        lines = []
        for label, value in pairs:
            bar_len = int(value / max_val * width) if max_val else 0
            lines.append(f"{label.ljust(max_label)} | {'#' * bar_len} {value:g}")
        return "\n".join(lines)
    lines = []
    for level in range(width, 0, -2):
        row = ""
        for _, value in pairs:
            row += " ## " if value / max_val * width >= level else "    "
        lines.append(row)
    lines.append(" ".join(l[:3].center(4) for l, _ in pairs))
    lines.append(" ".join(f"{v:g}".center(4) for _, v in pairs))
    return "\n".join(lines)

def parse(text):
    pairs = []
    for part in text.split(","):
        if ":" not in part:
            raise ValueError(part)
        label, value = part.rsplit(":", 1)
        pairs.append((label.strip(), float(value)))
    return pairs

def main():
    p = argparse.ArgumentParser(description="Draw an ASCII bar chart from label:value pairs.")
    p.add_argument("data", nargs="?", default="Python:90,JavaScript:75,Go:50,Rust:40",
                   help="Comma-separated label:value pairs, e.g. 'A:10,B:20'")
    p.add_argument("--width", type=int, default=40, help="Max bar width (default 40)")
    p.add_argument("--vertical", action="store_true", help="Draw a vertical chart instead")
    args = p.parse_args()
    try:
        pairs = parse(args.data)
    except ValueError:
        print("Error: data must be label:value pairs, e.g. 'Python:90,Go:50'")
        return 1
    print(chart(pairs, args.width, args.vertical))
    return 0

if __name__ == "__main__":
    sys.exit(main())
