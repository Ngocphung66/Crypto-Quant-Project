import pandas as pd
import numpy as np

class Backtester:
    def __init__(self, data, initial_capital=10000, position_size=1.0):
        self.data = data.copy()
        self.initial_capital = initial_capital
        self.position_size = position_size
        self.position = 0
        self.cash = initial_capital
        self.equity_curve = []
        self.trades = []

    # Create Buy/Sell Signal
    def generate_signals(self):
        self.data['Signal'] = np.where(self.data['EMA_20'] > self.data['EMA_50'], 1, -1)

    def run_backtest(self):
        for i in range(1, len(self.data)):
            row = self.data.iloc[i]
            prev_row = self.data.iloc[i-1]

            # Khi có tín hiệu BUY mà chưa có vị thế
            if row['Signal'] == 1 and self.position == 0:
                entry_price = row['Close']
                size = (self.cash * self.position_size) / entry_price
                self.position = size
                self.cash -= size * entry_price
                self.trades.append({'Date': row.name, 'Type': 'BUY', 'Price': entry_price, 'Size': size})

            # Khi có tín hiệu SELL mà đang có vị thế
            elif row['Signal'] == -1 and self.position > 0:
                exit_price = row['Close']
                self.cash += self.position * exit_price
                self.trades.append({'Date': row.name, 'Type': 'SELL', 'Price': exit_price, 'Size': self.position})
                self.position = 0
            
            # Cập nhật equity hàng ngày
            current_value = self.cash + self.position * row['Close']
            self.equity_curve.append(current_value)

        self.data['Equity'] = pd.Series(self.equity_curve, index=self.data.index[1:])

    def performance_summary(self):
        total_return = (self.equity_curve[-1] - self.initial_capital) / self.initial_capital * 100
        returns = pd.Series(self.equity_curve).pct_change().dropna()
        sharpe = np.sqrt(252) * returns.mean() / returns.std() if returns.std() != 0 else 0
        max_dd = self.max_drawdown()

        print(f"Total Return: {total_return:.2f}%")
        print(f"Sharpe Ratio: {sharpe:.2f}")
        print(f"Max Drawdown: {max_dd:.2f}%")
        return total_return, sharpe, max_dd

    def max_drawdown(self):
        equity = pd.Series(self.equity_curve)
        rolling_max = equity.cummax()
        drawdown = (equity - rolling_max) / rolling_max
        return drawdown.min() * 100

    def get_trades_log(self):
        return pd.DataFrame(self.trades)
