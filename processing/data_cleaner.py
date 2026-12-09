import pandas as pd


def clean_books(data):
    df = pd.DataFrame(data)

    # Remove duplicate product URLs
    df = df.drop_duplicates(subset="product_url", keep="last")

    # Remove records with missing essential values
    df = df.dropna(
        subset=["name", "price", "rating", "product_url"]
    )

    # Standardize text columns
    df["name"] = df["name"].str.strip()
    df["rating"] = df["rating"].str.strip()
    df["availability"] = df["availability"].str.strip()

    # Ensure price is numeric
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df = df.dropna(subset=["price"])

    return df.reset_index(drop=True)
