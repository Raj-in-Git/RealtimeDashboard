import os
import oracledb

# Use a timezone Oracle recognizes
os.environ['ORA_SDTZ'] = 'Asia/Calcutta'
os.environ['NLS_DATE_LANGUAGE'] = 'ENGLISH'
os.environ['NLS_TIMESTAMP_FORMAT'] = 'YYYY-MM-DD HH24:MI:SS'

def get_oracle_conn():
    """
    Thin mode connection with ORA_SDTZ to fix ORA-01882
    """
    conn = oracledb.connect(
        user = "PDATMC8",
        password = "atmopda",
        dsn = "OPCONMES"
    )
    return conn

# Usage
try:
    conn = get_oracle_conn()
    print("Connected successfully!")
except oracledb.DatabaseError as e:
    print("Connection failed:", e)
