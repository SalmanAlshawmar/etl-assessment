# ETL Assessment

This repo contains ETL pipeline that cleans a dirty sales CSV and prints revenue.

## Files
- `etl_pipeline.py` — the ETL script.
- `sales_transactions.csv` —  datasets.
- `explanation.md` — # Technical issues & fixes
- `README.md` — this file.

## Requirements
- Python 3.9+
- pandas (≥ 1.5 recommended)

```bash
python -m pip install --upgrade pip
pip install pandas
```

## What the script does

1. **Load CSV** — raises a clear (`FileNotFoundError` if missing).  
2. **Data Safety** — `clean_data` function starts with `df = df.copy()`.  
3. **Standardize columns** — strip + lowercase; drop duplicates.  
4. **Clean fields:**
   - `product_id` → lowercase/trim  
   - `product_name` → lowercase/trim and map to canonical labels  
5. **Handle Dates** — parse mixed formats; **forward-fill** missing `transaction_date` values.  
6. **Quantities** — keep only `quantity > 0` (exclude returns/cancellations).  
7. **Prices** — fill missing `unit_price` via `{"iphonex": 999.99, "s20": 850.00, "pixel6": 599.50}`.  
8. **Revenue** — compute `total_revenue = unit_price * quantity`.  
9. **Aggregate** — group by normalized `product_name`, sum total revenue per product, sorted descending.  

---

## Assumptions

- Negative or zero quantities represent returns/cancellations → excluded from revenue.  
- Only known product IDs are imputed with fixed prices (`iphonex`, `s20`, `pixel6`).  
- Dates are forward-filled if missing, inheriting the last valid date.  


### Sample output
```text
=== DATA PREVIEW: BEFORE CLEANING ===
            .
            .
            .
... 13 rows × 7 columns
----------------------------------------

=== REVENUE SUMMARY ===
product_name
Samsung Galaxy S20    7650.00
Apple iPhone X        6999.93
Google Pixel 6        3597.00
----------------------------------------

=== DATA PREVIEW: AFTER CLEANING ===
            .
            .
            .
... 11 rows × 8 columns
