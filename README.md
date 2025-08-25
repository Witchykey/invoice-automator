# Weekend Invoice Automator

A no-frills Python tool that watches a folder for PDFs, extracts vendor, date, and amount using OCR + regex, and saves the results to a CSV. Built with clean OOP and just enough structure to make it reliable—and fun to extend.

## Why this exists
Because manually copying invoice data is tedious. Drop a PDF in your `inbox/`, and this script does the data wrangling for you.

## Quickstart
```bash
# Clone the repo
git clone https://github.com/Witchykey/invoice-automator.git
cd invoice-automator

# Setup
python3 -m venv .venv
source .venv/bin/activate
pip install -e .

# Run once
invoice-automator process ./inbox/sample.pdf --out ./out/parsed.csv

# Or keep watching a folder
invoice-automator watch --inbox ./inbox --out ./out/parsed.csv
