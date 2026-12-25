"""Recalculate every price claim in the essay from the CSVs in data/ and print PASS or FAIL beside each.

Run from anywhere:  python3 scripts/check.py
Needs Python 3.8 or later and nothing else.
"""
import csv
import math
import sys
from collections import Counter
from decimal import Decimal
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
SALE = "2025-05-08"
results = []


def load(name):
    with open(DATA / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(label, actual, expected):
    ok = actual == expected
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {label:<70} {actual}" + ("" if ok else f"  (expected {expected})"))


def section(name):
    print(f"\n{name}")


def D(text):
    return Decimal(text)


def percent(part, whole, digits=1):
    return round(float(100 * part / whole), digits)


section("Samuel French paperbacks (samuel_french_books.csv)")
books = load("samuel_french_books.csv")
start = Counter(b["price_before"] for b in books)
now = Counter(b["price_2026_11_05"] for b in books)
town = next(b for b in books if b["title"] == "Our Town")
check("Books", len(books), 11)
check("Books that went up", sum(D(b["price_after"]) > D(b["price_before"]) for b in books), 11)
check("Started at $10.95", start["10.95"], 10)
check("Copenhagen, before and after", next((b["price_before"], b["price_2026_11_05"]) for b in books if b["title"] == "Copenhagen"), ("11.95", "14.00"))
check("At $13 in November 2026", now["13.00"], 5)
check("At $15 in November 2026", now["15.00"], 5)
check("Our Town, before", (town["date_before"], town["price_before"]), ("2026-01-14", "10.95"))
check("Our Town, after", (town["date_after"], town["price_after"]), ("2026-05-21", "15.00"))
check("Every 'before' price is from after the May 8, 2025 sale", all(b["date_before"] > SALE for b in books), True)
check("Books with a price from before the sale as well", sum(b["date_before_sale"] < SALE for b in books), 11)

section("Samuel French e-books (samuel_french_ebooks.csv)")
ebooks = load("samuel_french_ebooks.csv")
check("E-books", len(ebooks), 5)
check("Each went up by exactly $2", {D(e["price_after"]) - D(e["price_before"]) for e in ebooks} == {D("2.00")}, True)

section("Minimum nightly fees (nightly_fees.csv)")
fees = load("nightly_fees.csv")
check("Plays with a comparable fee", len(fees), 8)
check("All eight are among the eleven", {f["title"] for f in fees} <= {b["title"] for b in books}, True)
check("Fees that changed", sum(f["fee_before"] != f["fee_after"] for f in fees), 0)

section("Dramatists Play Service books in Concord's shop (dps_books.csv)")
dps = load("dps_books.csv")
tier = {"13.00", "14.00", "15.00"}
check("Books", len(dps), 23)
check("Already $13, $14 or $15 at the first reading", sum(b["first_price"] in tier for b in dps), 21)
check("At $13, $14 or $15 in November 2026", sum(b["price_2026_11_05"] in tier for b in dps), 23)
check("Already $13 in 2023", sum(b["first_date"] < "2024" and b["first_price"] == "13.00" for b in dps), 2)

section("Dramatic Publishing, a separate company (dramatic_publishing.csv)")
drama = load("dramatic_publishing.csv")
check("Plays", len(drama), 20)
check("Books, each up by exactly $1", {D(b["book_after"]) - D(b["book_before"]) for b in drama} == {D("1.00")}, True)
check("Nightly fees, each up by exactly $10", {D(b["fee_after"]) - D(b["fee_before"]) for b in drama} == {D("10.00")}, True)

section("The Our Town order (order_example.csv; the two shares are assumptions)")
x = {r["item"]: D(r["value"]) for r in load("order_example.csv")}
check("Prices match samuel_french_books.csv", (x["old_book_price"], x["new_book_price"]), (D(town["price_before"]), D(town["price_after"])))
fee_total = x["performances"] * x["fee_per_performance"]
old_books, new_books = x["books_in_order"] * x["old_book_price"], x["books_in_order"] * x["new_book_price"]
extra = new_books - old_books
fs, bs = x["writer_share_of_fee"], x["writer_share_of_books"]
old_writer, new_writer = fs * fee_total + bs * old_books, fs * fee_total + bs * new_books
old_house, new_house = fee_total + old_books - old_writer, fee_total + new_books - new_writer
check("Extra cost of the order", f"${extra:.2f}", "$85.05")
check("Tickets needed to cover it", math.ceil(extra / x["ticket_price"]), 9)
check("Writer's part of the extra", f"${new_writer - old_writer:.3f}", "$8.505")
check("House's part of the extra, before costs", f"${new_house - old_house:.3f}", "$76.545")
check("Writer's part if it had gone on the fee", f"${extra * fs:.2f}", "$68.04")
check("Writer's total at the new price", f"${new_writer:.2f}", "$447.50")
check("House's total at the new price, before costs", f"${new_house:.2f}", "$387.50")
check("Writer's share of the order before, percent", percent(old_writer, fee_total + old_books), 58.5)
check("Writer's share of the order after, percent", percent(new_writer, fee_total + new_books), 53.6)
check("Schools the house can lose and break even, percent", percent(new_house - old_house, new_house), 19.8)
check("  That is almost one in", round(float(new_house / (new_house - old_house)), 1), 5.1)
check("Schools the writer can lose and break even, percent", percent(new_writer - old_writer, new_writer), 1.9)
check("  That is about one in", round(float(new_writer / (new_writer - old_writer))), 53)

section("The same order in July 2022 and November 2026 (order_2022_comparison.csv)")
y = {r["item"]: D(r["value"]) for r in load("order_2022_comparison.csv")}
def split(fee, book):
    rights, scripts = x["performances"] * fee, x["books_in_order"] * book
    writer = fs * rights + bs * scripts
    return rights + scripts, writer, rights + scripts - writer
then, today = split(y["fee_2022"], y["book_2022"]), split(y["fee_2026"], y["book_2026"])
check("School paid in 2022", f"${then[0]:.2f}", "$708.95")
check("School pays in 2026", f"${today[0]:.2f}", "$835.00")
check("Extra for the school", f"${today[0] - then[0]:.2f}", "$126.05")
check("Writer's part of the extra", f"${today[1] - then[1]:.3f}", "$26.605")
check("House's part of the extra, before costs", f"${today[2] - then[2]:.3f}", "$99.445")
check("Writer's total, percent change", percent(today[1] - then[1], then[1]), 6.3)
check("House's total, percent change, before costs", percent(today[2] - then[2], then[2]), 34.5)
check("Consumer prices, percent change", percent(y["cpi_u_2026"] - y["cpi_u_2022"], y["cpi_u_2022"]), 13.4)

section("Fee increases before the sale (fee_history.csv)")
hist = load("fee_history.csv")
rise = Counter((h["old_fee"], h["new_fee"]) for h in hist)
check("Plays", len(hist), 8)
check("Went from $125 to $130", rise[("125.00", "130.00")], 7)
check("Admissions went from $100 to $120", rise[("100.00", "120.00")], 1)
check("Every new fee was posted before the May 8, 2025 sale", all(h["new_date"] < SALE for h in hist), True)

section("Polly's year (order_example.csv; an invented example)")
rights = x["polly_schools"] * x["polly_fee_per_school"]
copies = x["polly_schools"] * x["polly_books_per_school"]
scripts = copies * x["polly_book_price"]
check("Books", copies, 216)
check("Spent on performances", f"${rights:,.2f}", "$1,200.00")
check("Spent on books", f"${scripts:,.2f}", "$2,808.00")
check("Polly, from performances", f"${fs * rights:,.2f}", "$960.00")
check("Polly, from books", f"${bs * scripts:,.2f}", "$280.80")
check("Polly, total", f"${fs * rights + bs * scripts:,.2f}", "$1,240.80")

section("Links")
for name in ("samuel_french_books.csv", "samuel_french_ebooks.csv", "samuel_french_all_readings.csv", "nightly_fees.csv", "dps_books.csv", "dramatic_publishing.csv", "fee_history.csv", "reported_fees.csv", "order_2022_comparison.csv"):
    rows = load(name)
    links = [v for r in rows for k, v in r.items() if k.startswith("url")]
    check(f"{name}: every price has a link", bool(links) and all(v.startswith("https://") for v in links), True)

print(f"\n{sum(results)} of {len(results)} checks passed.")
sys.exit(0 if all(results) else 1)
