# The Check: the data

The prices and arithmetic behind Part Two of a series on who licenses American plays, by Jared Harbour. The data for Part One is at [every-paddle-data](https://github.com/jharbour24/every-paddle-data).

**Essay:** [link to come]

A school that puts on a play pays a fee for each performance and buys a script for each actor. Concord has owned Samuel French since 2018. On May 8, 2025, it bought Dramatists Play Service (DPS), Samuel French's longtime rival. These files show what happened to some script prices in Concord's shop, and who gets the extra money under a stated set of assumptions.

## What each file supports

| File | Finding |
|---|---|
| `data/samuel_french_books.csv` | Eleven Samuel French paperbacks, all of which went up. Ten started at $10.95 and one at $11.95. By November 2026, five were $13, one was $14 and five were $15. |
| `data/samuel_french_ebooks.csv` | Five of the eleven also come as e-books. Each went from $9.95 to $11.95. |
| `data/nightly_fees.csv` | For eight of the eleven, the minimum fee per performance could be compared from after the sale to November 2026. None changed. |
| `data/dps_books.csv` | Of 23 DPS books, 21 were already $13, $14 or $15 the first time a price was found in Concord's shop. Two were $13 in 2023, before the sale. |
| `data/dramatic_publishing.csv` | Twenty plays from Dramatic Publishing, a separate company. Every book went up $1 and every nightly fee $10. |
| `data/samuel_french_all_readings.csv` | Every price found for the eleven paperbacks and five e-books, 2022 to 2026. |
| `data/fee_history.csv` | Before the sale, Concord had already raised the minimum fee on all eight of those plays: seven from $125 to $130, and *Admissions* from $100 to $120. |
| `data/order_2022_comparison.csv` | The *Our Town* order at July 2022 and November 2026 prices, with the Consumer Price Index for both months. |
| `data/reported_fees.csv` | Fees a playwright and a teacher reported on a public message board in 2023. Not independently checked. |
| `data/order_example.csv` | Inputs to the essay's examples, marked observed, assumption or example. |

## What these prices don't show

- **Why prices rose.** Nothing here gives a reason, and Dramatic Publishing raised its prices too.
- **The day they rose.** Each price is a reading on one date. The change came somewhere between two readings.
- **What DPS charged on its own.** Its prices here come from Concord's shop, which sold some DPS books before the sale.
- **What any school paid.** These are list prices and posted minimum fees.
- **What any writer earned.** See the next section.

## The assumptions

The essay's examples give the writer **80 percent of the performance fee and 10 percent of the book's list price**. Both are assumptions. No contract for *Our Town* was seen, and these aren't the Wilder estate's terms. "The house" means the licensing company's part before printing or any other cost.

With those shares, four performances of *Our Town* and 21 books cost $85.05 more at the new book price. The writer gets $8.51 of it and the house $76.54. The writer's total goes up, but their share of the order falls from 58.5 to 53.6 percent.

Between July 4, 2022 and November 2026 the same order went from $708.95 to $835. Of the extra $126.05, the writer gets $26.61 and the house $99.44. The writer's total rose 6.3 percent and the house's 34.5 percent, before the house's costs. Consumer prices rose 13.4 percent.

If some schools stop ordering, the house's total stays level until it loses 19.8 percent of them, almost one in five. The writer's stays level until 1.9 percent, about one in 53. This is arithmetic. No school in the data is known to have stopped.

## Check the numbers

You need Python 3.8 or later and nothing else.

```bash
python3 scripts/check.py
```

It recalculates every number above from the CSVs, along with the essay's twelve-school example, and prints PASS or FAIL beside each.

## Read next

- [METHODOLOGY.md](METHODOLOGY.md): how the plays and prices were chosen, and the limits
- [DATA_DICTIONARY.md](DATA_DICTIONARY.md): every column in every file

## Report an error

Open an issue on this repo with the file, the title, what's wrong, and a public link that shows the right answer.

## License

Code: see [LICENSE](LICENSE). Data and documentation: see [LICENSE-DATA.md](LICENSE-DATA.md). Neither covers third-party material, including play titles, company names, and the pages the links point to. To cite this work, see [CITATION.cff](CITATION.cff).
