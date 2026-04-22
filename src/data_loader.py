import pandas as pd

def load_data(sentiment_path, trader_path):
    sentiment = pd.read_csv(sentiment_path)
    trader = pd.read_csv(trader_path)
    return sentiment, trader
