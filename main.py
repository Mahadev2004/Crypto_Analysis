from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.analysis import *
from src.visualization import *

def main():
    sentiment_path = "data/raw/fear_greed_index.csv"
    trader_path = "data/raw/historical_data.csv"

    sentiment, trader = load_data(sentiment_path, trader_path)
    df = preprocess_data(sentiment, trader)

    print("\n=== Avg PnL ===")
    print(sentiment_profit_analysis(df))

    print("\n=== Win Rate ===")
    print(win_rate_analysis(df))

    print("\n=== Side Analysis ===")
    print(side_analysis(df))

    print("\n=== Top Traders ===")
    print(top_traders_analysis(df))

    plot_pnl_by_sentiment(df, "outputs/plots")
    plot_win_rate(df, "outputs/plots")

if __name__ == "__main__":
    main()
