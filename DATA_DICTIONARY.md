# Data dictionary

All files are UTF-8 CSVs with a header row. Dates are YYYY-MM-DD and prices are US dollars. Every `url` column links to the page where the price beside it was read.

## samuel_french_books.csv and samuel_french_ebooks.csv
One row per title.

| Column | Meaning |
|---|---|
| `title`, `isbn` | Title and ISBN of the edition |
| `price_before`, `date_before`, `url_before` | Last reading at the old price |
| `price_after`, `date_after`, `url_after` | First reading at the new price |
| `price_2026_11_05`, `url_2026_11_05` | Price on November 5, 2026 |
| `last_price_before_sale`, `date_before_sale`, `url_before_sale` | Latest reading before Concord bought DPS on May 8, 2025 |

## samuel_french_all_readings.csv
One row per title, format and date.

| Column | Meaning |
|---|---|
| `title`, `isbn` | Title and ISBN of the edition |
| `format` | `paperback` or `e-book` |
| `date`, `price`, `url` | The reading |

## nightly_fees.csv
One row per play. Fees are posted minimums for one performance.

| Column | Meaning |
|---|---|
| `title` | Title of the play |
| `fee_before`, `date_before`, `url_before` | Latest fee found in 2025, after the sale and before the book price rose |
| `fee_after`, `date_after`, `url_after` | Fee on November 5, 2026 |
| `last_fee_before_sale`, `date_before_sale`, `url_before_sale` | Latest fee found before the sale |

## fee_history.csv
One row per play. Fees are posted minimums for one performance.

| Column | Meaning |
|---|---|
| `title` | Title of the play |
| `old_fee`, `old_first_date`, `url_old_first`, `old_last_date`, `url_old_last` | The old fee, and the first and last readings found at it |
| `new_fee`, `new_date`, `url_new` | The new fee, and a reading of it from before the sale |

## reported_fees.csv
One row per amount.

| Column | Meaning |
|---|---|
| `reported_by`, `posted`, `url` | Who gave the figure, when, and where |
| `publisher`, `what`, `period`, `amount` | What the figure is for |

## order_2022_comparison.csv
One row per input. `date` is a day for prices and a month for the Consumer Price Index.

| Column | Meaning |
|---|---|
| `item`, `value`, `date`, `url` | Name, value, date and source |

## dps_books.csv
One row per title.

| Column | Meaning |
|---|---|
| `title`, `isbn` | Title and ISBN of the edition |
| `first_price`, `first_date`, `url_first` | Earliest price found in Concord's shop |
| `price_2026_11_05`, `url_2026_11_05` | Price on November 5, 2026 |

## dramatic_publishing.csv
One row per play.

| Column | Meaning |
|---|---|
| `title` | Title of the play |
| `book_before`, `fee_before`, `date_before`, `url_before` | Script price and nightly fee at the earlier reading |
| `book_after`, `fee_after`, `date_after`, `url_after` | The same on November 6, 2026 |

## order_example.csv
One row per input to the essay's examples.

| Column | Meaning |
|---|---|
| `item`, `value` | Name and value. Shares are fractions, so 0.80 is 80 percent. |
| `kind` | `observed` (from the price files), `assumption` (not known) or `example` (chosen for the illustration) |
| `note` | Where it comes from |
