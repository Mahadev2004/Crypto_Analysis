def sentiment_profit_analysis(df):
    return df.groupby('sentiment')['Closed PnL'].mean()

def win_rate_analysis(df):
    return df.groupby('sentiment')['win'].mean()

def side_analysis(df):
    return df.groupby(['sentiment', 'Side'])['Closed PnL'].mean()

def top_traders_analysis(df):
    top = df.groupby('Account')['Closed PnL'].sum().nlargest(10)
    df['top_trader'] = df['Account'].isin(top.index)
    return df.groupby(['top_trader', 'sentiment'])['Closed PnL'].mean()
