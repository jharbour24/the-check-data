# Methodology

## Where the prices come from

Prices were read from product pages in Concord Theatricals' US shop and on Dramatic Publishing's site. Earlier prices come from copies saved by the Internet Archive. The latest come from the live sites on November 5, 2026 (Concord) and November 6, 2026 (Dramatic Publishing). Each row links to the page it came from.

Concord's paperbacks and e-books were matched by ISBN, so each comparison is the same edition on both dates. Large-print and stage manager's editions aren't included.

## Samuel French: eleven books

The starting point was a list of 30 Samuel French plays. Eleven had two different prices on saved or live pages from after May 8, 2025, and those are the ones included. For the other 19, only one price was found after the sale, so no change could be measured. By November 5, 2026, all 30 were between $13 and $15.

- `price_before` is the last reading at the old price.
- `price_after` is the first reading at the new price.
- `last_price_before_sale` is the latest reading from before May 8, 2025.

For *Admissions*, *Marjorie Prime* and *Shakespeare in Love*, the last price found before the sale is the same as the `price_before`, $10.95. For the other eight, the last one found is from 2022, when all eight were $9.95. Those had gone up by at least $1 before the larger increase, and the readings can't show whether that was before or after the sale.

The eleven weren't picked at random and don't stand for the whole catalog.

## Nightly fees: eight plays

The fee is the minimum per performance posted on the play's licensing page. Actual quotes can be higher. A play is included if a fee was found after the sale but before its old book price was last seen, and again on November 5, 2026. The fee matched on both dates for all eight. A change that was later reversed wouldn't show.

## Fees before the sale: the same eight plays

`fee_history.csv` uses the same licensing pages. `old_first_date` and `old_last_date` are the first and last readings found at the old fee, and `new_date` is a reading at the new one from before May 8, 2025. Not every saved page was read, so the change falls somewhere between `old_last_date` and `new_date`, and for *Gem of the Ocean* and *Skylight* that window is wide.

## Reported fees

`reported_fees.csv` holds amounts people gave in a public Educational Theatre Association thread in April and May 2023. DPS belonged to Broadway Licensing then. The amounts are theirs and weren't checked against invoices.

## DPS: 23 books

These are the DPS plays, out of 262 matched by ISBN to old DPS catalogs, for which the Internet Archive had a priced copy of Concord's shop page from before November 2026. Twenty of the 23 copies date from December 2025 or later. `first_price` is the earliest price found, not the price when the book first went on sale.

Two of the 23 started at $11: *Silent Sky* in March 2023 and *These Shining Lives* in December 2025. Both were $15 by November 2026.

## Dramatic Publishing: 20 plays

These are plays with a book price and nightly fee found on two dates. The earlier dates run from February 2023 to January 2025, so the periods differ from the Samuel French ones and shouldn't be compared as rates.

## The examples

`order_example.csv` marks each input as observed, assumption or example. The *Our Town* order uses the performances and book count in a Deer Creek, Oklahoma, school board document from October 2026. Shipping, tax and agents' commissions are left out.

`order_2022_comparison.csv` prices the same order on July 4, 2022, when the Internet Archive saved both the licensing page and the shop page, and on November 5, 2026. Both use the assumed 80 and 10 percent shares. Inflation is the CPI-U, all items, not seasonally adjusted, for July 2022 and November 2026.

"Polly" is an invented playwright, and her twelve schools are invented too.

## Gaps

- The November 2026 readings link to live pages, which can change. For *Ma Rainey's Black Bottom*, *Murder on the Orient Express* and *Skylight*, that live page is the only source for the new price. The same is true of all 20 Dramatic Publishing plays.
- Concord hasn't published a date or a reason for the change in book prices that we could find.
- The pages themselves belong to their publishers and aren't included here.
