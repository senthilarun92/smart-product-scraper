import pandas as pd


def clean_api_data(data):
    df = pd.DataFrame(data)

    # Remove duplicate post IDs
    df = df.drop_duplicates(subset="post_id", keep="last")

    # Remove records with missing essential values
    df = df.dropna(
        subset=["post_id", "user_id", "title", "body"]
    )

    # Standardize text columns
    df["title"] = df["title"].str.strip()
    df["body"] = df["body"].str.strip()

    # Validate numeric IDs
    df["post_id"] = pd.to_numeric(
        df["post_id"], errors="coerce"
    )
    df["user_id"] = pd.to_numeric(
        df["user_id"], errors="coerce"
    )

    df = df.dropna(subset=["post_id", "user_id"])

    return df.reset_index(drop=True)
