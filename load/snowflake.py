import os
import snowflake.connector
from snowflake.connector.pandas_tools import write_pandas
from dotenv import load_dotenv

load_dotenv()

def load_to_snowflake(df, table_name):

    conn = snowflake.connector.connect(
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
        database=os.getenv("SNOWFLAKE_DATABASE"),
        schema=os.getenv("SNOWFLAKE_SCHEMA")
    )

    # ❗ penting: auto create table
    success, nchunks, nrows, _ = write_pandas(
        conn,
        df,
        table_name.upper(),
        auto_create_table=True
    )

    print(f"Inserted rows into {table_name}: {nrows}")

    conn.close()

