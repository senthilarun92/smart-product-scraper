import os


def export_books(df):
    os.makedirs("exports", exist_ok=True)

    csv_path = "exports/books_data.csv"
    excel_path = "exports/books_data.xlsx"

    df.to_csv(csv_path, index=False)
    df.to_excel(excel_path, index=False)

    print("CSV export completed:", csv_path)
    print("Excel export completed:", excel_path)
