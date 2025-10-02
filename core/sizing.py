import pandas as pd

def position_sizing(df: pd.DataFrame, equity: float = 10000, pct_per_trade: float = 0.1) -> pd.DataFrame:
    df['Position_Size'] = equity * pct_per_trade / df['Close']
    return df
