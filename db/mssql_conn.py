from sqlalchemy import create_engine
import urllib

def get_mssql_engine():
    server = r"BAND-C-00164\SQLEXPRESS"
    database = "LineControlDB"
    driver = "ODBC Driver 17 for SQL Server"

    params = urllib.parse.quote_plus(
        f"DRIVER={{{driver}}};SERVER={server};DATABASE={database};Trusted_Connection=yes;"
    )
    engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")
    return engine
