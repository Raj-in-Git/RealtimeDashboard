def sanitize_value(val):
    if isinstance(val, bytes):
        try:
            return val.decode('utf-8')
        except UnicodeDecodeError:
            return val.hex()
    return val

def sanitize_dataframe(df):
    # Column-wise apply instead of deprecated applymap
    for col in df.columns:
        df[col] = df[col].apply(sanitize_value)
    return df
