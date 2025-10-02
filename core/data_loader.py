import pandas as pd

#  Load OHLCV data from a CSV file. Assumes there is a 'Date' column
def load_data(filepath: str):
    df = pd.read_csv(filepath)
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df = df.sort_values('Date').reset_index(drop=True)
    df.set_index('Date', inplace=True)
    return df

# Convert or localize all timestamps to the same timezone (default: UTC)
def normalize_timezone(df: pd.DataFrame, tz: str = "UTC"):
    if df.index.tz is None:
        df.index = df.index.tz_localize(tz)
    else:
        df.index = df.index.tz_convert(tz)
    return df

# Handle missing values using forward fill and backward fill, then drop any remaining NaNs.
def handle_missing_values(df: pd.DataFrame):
    df = df.ffill().bfill()
    df.dropna(inplace=True)
    return df


