# Nalam Pharmacy: Monthly Store Performance Pack

## About

This project analyses the monthly sales and store performance of Nalam Pharmacy across 14 stores in Tamil Nadu. It is prepared for Meena, Head of Operations, to understand store performance, product sales, customer behaviour and revenue trends. The analysis helps identify top-performing stores and product categories and supports better business decisions.

## Data

The project uses five raw CSV tables exported from the Nalam Pharmacy dataset:

- `stores.csv` – Store details, locations, regions and opening dates.
- `products.csv` – Product names, categories, selling prices and costs.
- `invoices.csv` – Invoice dates, store IDs, customer types and payment modes.
- `invoice_lines.csv` – Product quantities, prices, discounts and returns.
- `targets.csv` – Store-wise sales targets.

The Midstone 2 cleaning process removed duplicate invoice and invoice-line records, corrected invoice dates, filled missing discount values with appropriate defaults and removed return records. The cleaned datasets are stored in `data/clean/`.

## How to run

1. Create and activate a Python virtual environment:

   `python -m venv .venv`

2. Install the required packages:

   `pip install pandas matplotlib seaborn jupyter`

3. Run the cleaning script:

   `python scripts/clean.py`

4. Run the database loading script:

   `python scripts/load_db.py`

5. Open `notebooks/analysis.ipynb` in Jupyter Notebook or VS Code and run all cells.

6. SQL analysis queries are available in `sql/queries.sql`.

## Findings

- The total revenue for Q1 2025 was ₹21,19,288.15.
- Nalam T. Nagar was identified as the top-performing store in the analysis.
- Prescription was identified as the leading product category.
- The cleaned dataset contained 7,900 invoices and 15,806 invoice-line records across 14 stores and 32 products.