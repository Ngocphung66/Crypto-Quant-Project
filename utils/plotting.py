import matplotlib.pyplot as plt

# Equity curve
def plot_equity_curve(df):
    plt.figure(figsize=(12,5))
    plt.plot(df['Equity'], label='Equity Curve')
    plt.title('Backtest Equity Curve')
    plt.legend()
    plt.show()
