# Explanation (Technical issues & fixes)

## 1) Loading the file
**Issue:** code used `sales_transaction.csv` (missing “s”)

**Fix:** read `sales_transactions.csv` and create a `FileNotFoundError`.

## 2) effects on the input DataFrame
**Issue:** Original DataFrame (caller) was altered after `df.drop_duplicates(inplace=True))` was called.

**Fix:** start with `df = df.copy()` and perform all edits on that copy.

## 3) Dropping duplicates
**Issue:** `df.drop_duplicates()` was called without assigning back or `inplace=True`.

**Fix:** `df.drop_duplicates(inplace=True)` is used.

## 4) Dates in mixed formats and blanks
**Issue:** Dataset contains `YYYY-MM-DD, YYYY/MM/DD, and MM/DD/YYYY`. Mixed date formats and some dates are missing.

**Fix:**  use `pd.to_datetime(..., errors="coerce")` and fil missing rows with the last row date.

## 5) Quantity filter
**Issue:** `df['quantity'] < 0`, Assume zero quantities (cancellations) and negative quantities (returns) so, they should not be counted.

**Fix:**   `quantity > 0`. Rows with zero or negative quantity are removed.

## 6) Total revenue calculation
**Issue:** `unit_price + quantity` addition instead of multiplication.  

**Fix:** `total_revenue = unit_price * quantity`.

## 7) Missing prices
**Issue:** rows with empty `unit_price`, producing `NaN` revenue.  

**Fix:** using a `price_map = {"iphonex": 999.99, "s20": 850.00, "pixel6": 599.50}`, We Assume the prices are fixed so, we make them same as the others.

## 8) Product grouping
**Issue:** grouped by `product_id` instead of `product_name`.  

**Fix:** group by **product_name**.

## 9) Name normalization
**Issue:** Names had case/spacing inconsistencies (e.g., `apple iphone x `).

**Fix:** normalize them by removing spaces and fixing case.
