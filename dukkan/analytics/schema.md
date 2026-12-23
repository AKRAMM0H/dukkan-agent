# Dukkan store database — what the analytics agent may query

TODO (Lab 3c, step 1): describe every allowed table and column in one line each.
The agent reads this file in its instruction, so a missing or vague column means invented SQL.
Say how dates are stored and how to compare them, and the units of money.
Inspect the real columns with:  python -c "import sqlite3; c=sqlite3.connect('data/orders.db'); print([r for r in c.execute('select sql from sqlite_master')])"

Do NOT describe the customers table: it is not on the allow-list.

## orders — one row per order
- `order_id` TEXT: e.g. DK-10482
- ...

## order_items

## products

## deliveries

## returns
