# General Notes for now

## File Structure

money/
    app/
        main.py         # routes
        db.py           # SQLite connection
        models.py       # tables
        importer.py     # CSV parsing + dedupe
        rules.py        # auto-categorization
        queries.py      # the numbers behind charts
        templates/
        static/         # Chart.js, CSS
    data/               # finance.db lives here (gitignored)
    .gitignore

## Core tables

accounts (id, name, type)
categories (id, name, parent_id)
transactions (id, account_id, date, amount_cents, description, merchant, category_id)
category_rules (pattern, category_id)
budgets (category_id, month, amount_cents)