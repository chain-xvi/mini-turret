"""Every hardware or robotics project costs at most €20.00 including
21% NL VAT, excluding shipping. Count whole DIY purchase units from
TinyTronics, Bits & Parts or HobbyElectronica. Reuse scraps, no printer needed.
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAP = 2000
REQUIRED = dict(zip("007204 000108 005939 000135 000116 007623 008080 001242".split(),
                    (1, 2, 2, 1, 1, 1, 1, 1)))


def money(cents):
    return f"€{cents // 100}.{cents % 100:02d}"


def check(path=ROOT / "parts.csv"):
    rows = []
    seen = set()
    total = 0
    with open(path, newline="", encoding="utf8") as stream:
        reader = csv.reader(stream, strict=True)
        if next(reader, []) != ["sku", "item", "qty", "eur", "url"]:
            raise ValueError("Invalid BOM header")
        for sku, item, qty, price, url in reader:
            if (not re.fullmatch(r"[0-9]{6}", sku) or sku in seen or not item.strip()
                    or not re.fullmatch(r"[1-9][0-9]*", qty)
                    or int(qty) < REQUIRED.get(sku, 1)
                    or not re.fullmatch(r"[0-9]+\.[0-9]{2}", price)
                    or not url.startswith("https://www.tinytronics.nl/en/")):
                raise ValueError(f"Invalid purchase line {sku}")
            seen.add(sku)
            unit = int(price.replace(".", ""))
            if not unit:
                raise ValueError("Missing price")
            cost = unit * int(qty)
            rows.append((sku, item, qty, money(unit), money(cost), url))
            total += cost
    if REQUIRED.keys() - seen:
        raise ValueError("Incomplete basket")
    if total > CAP:
        raise ValueError(f"{money(total)} exceeds {money(CAP)}")
    return rows, total


if __name__ == "__main__":
    print(money(check()[1]))
