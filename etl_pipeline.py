import pandas as pd

def load_data(path):
    try:
        return pd.read_csv(path)
    
    except FileNotFoundError:
        raise FileNotFoundError(f"file not found: {path}")
    
def clean_data(df):
    # so the original df is not modified
    df = df.copy()

    # remove duplicates directly
    df.drop_duplicates(inplace=True)

    # normalize column names
    df.columns = [c.strip().lower() for c in df.columns]

    # normalize and make sure they are string type.
    df["product_id"] = df["product_id"].astype(str).str.strip().str.lower()
    df["product_name"] = df["product_name"].astype(str).str.strip()

    # Convert messy date text into real ones
    df["transaction_date"] = pd.to_datetime(df["transaction_date"].astype(str).str.strip(), errors="coerce")

    # if a date is missing, fill it with the last date above it (1012 = date of 1011)
    df["transaction_date"] = df["transaction_date"].ffill()
    
    # keep positive quantities, negative likely means a return & zero means cancel
    df = df[df["quantity"] > 0]

    # fixed price for each product ID
    price_map = {"iphonex": 999.99, "s20": 850.00, "pixel6": 599.50}

    # Each r is one row of the df
    df["unit_price"] = df.apply(
    lambda r: price_map.get(r["product_id"], r["unit_price"]), axis=1
)

    # normalize product_name
    def normalize_name(name):
        s = " ".join(str(name).strip().split()).lower()

        mapping = {
            "apple iphone x": "Apple iPhone X",
            "samsung galaxy s20": "Samsung Galaxy S20",
            "google pixel 6": "Google Pixel 6",
        }
        return mapping.get(s, str(name).strip())

    df["product_name"] = df["product_name"].apply(normalize_name)


    # total revenue column
    df["total_revenue"] = df["unit_price"] * df["quantity"]


    return df

# Groups the rows by each product_name and find the sum.
def aggregate_data(df):
    return df.groupby("product_name")["total_revenue"].sum().sort_values(ascending=False)

def visualize(df, title=""):
    rows, cols = df.shape
    preview_n = 13
    title

    print(f"\n=== DATA PREVIEW: {title} ===")
    print(df.head(preview_n).to_string(index=False))

    if rows > preview_n:
        print(f"... {rows - preview_n} more rows")

    print(f"{rows} rows × {cols} columns")
    print("-" * 40)



def main():
    df = load_data("sales_transactions.csv")
    visualize(df, "BEFORE CLEANING")

    df_clean = clean_data(df)
    summary = aggregate_data(df_clean)

    print("\n=== REVENUE SUMMARY ===")
    print(summary.to_string())

    visualize(df_clean, "AFTER CLEANING")

if __name__ == "__main__":
    main()