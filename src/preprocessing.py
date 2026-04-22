import pandas as pd

def preprocess_data(sentiment, trader):
    sentiment['date'] = pd.to_datetime(sentiment['date'])

    trader['date'] = pd.to_datetime(
        trader['Timestamp IST'], format='%d-%m-%Y %H:%M'
    ).dt.date

    trader['date'] = pd.to_datetime(trader['date'])

    sentiment = sentiment[sentiment['date'] >= trader['date'].min()]

    merged = trader.merge(
        sentiment[['date', 'classification', 'value']],
        on='date',
        how='left'
    )

    def simplify(x):
        if 'Fear' in str(x):
            return 'Fear'
        elif 'Greed' in str(x):
            return 'Greed'
        else:
            return 'Neutral'

    merged['sentiment'] = merged['classification'].apply(simplify)
    merged['win'] = merged['Closed PnL'] > 0

    return merged
