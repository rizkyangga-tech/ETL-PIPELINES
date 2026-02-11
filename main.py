from extract.postgres import extract_table
from load.snowflake import load_to_snowflake

TABLES = ["products", "customers", "transactions"]

def main():

    for table in TABLES:
        print(f"Processing table: {table}")

        df = extract_table(table)
        print(f"Extracted rows: {len(df)}")

        load_to_snowflake(df, table)
        print(f"Loaded table: {table}")

if __name__ == "__main__":
    main()
