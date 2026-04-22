import matplotlib.pyplot as plt
import seaborn as sns
import os

def plot_pnl_by_sentiment(df, save_path):
    plt.figure()
    sns.barplot(x='sentiment', y='Closed PnL', data=df)
    plt.title('Average PnL by Sentiment')
    os.makedirs(save_path, exist_ok=True)
    plt.savefig(f"{save_path}/pnl_by_sentiment.png")
    plt.close()

def plot_win_rate(df, save_path):
    plt.figure()
    win_rate = df.groupby('sentiment')['win'].mean().reset_index()
    sns.barplot(x='sentiment', y='win', data=win_rate)
    plt.title('Win Rate by Sentiment')
    os.makedirs(save_path, exist_ok=True)
    plt.savefig(f"{save_path}/win_rate.png")
    plt.close()
