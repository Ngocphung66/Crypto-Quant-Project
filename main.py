from core.data_loader import load_data, normalize_timezone, handle_missing_values
from core.indicators import add_basic_indicators
from core.signals import generate_signals
from core.sizing import position_sizing
from backtest.engine import Backtester
from utils.plotting import plot_equity_curve

if __name__ == "__main__":
    df = load_data("data/data.csv")
    df = normalize_timezone(df)
    df = handle_missing_values(df)
    df = add_basic_indicators(df)
    df = generate_signals(df)
    df = position_sizing(df)

    bt = Backtester(df, initial_capital=10000, position_size=1.0)
    bt.generate_signals()
    bt.run_backtest()
    bt.performance_summary()

    plot_equity_curve(bt.data)
