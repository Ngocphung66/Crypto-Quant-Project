import numpy as np
import pandas as pd

"""
    Generate basic long/short signals based on EMA and RSI:
    - Long when price crosses above EMA20 and RSI is below 30 (oversold)
    - Short when price crosses below EMA20 and RSI is above 70 (overbought)

"""
def generate_signals(df: pd.DataFrame) -> pd.DataFrame:
    df['Signal'] = 0
    long_condition = (df['Close'] > df['EMA_20']) & (df['RSI_14'] < 30)
    short_condition = (df['Close'] < df['EMA_20']) & (df['RSI_14'] > 70)

    df.loc[long_condition, 'Signal'] = 1
    df.loc[short_condition, 'Signal'] = -1

    df['Signal'] = df['Signal'].replace(to_replace=0, method='ffill')
    return df
