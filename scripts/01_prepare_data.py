# %% Imports
import pandas as pd
import numpy as np
import os

# Force working directory to project root
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
print("Working directory:", os.getcwd())

os.makedirs("outputs", exist_ok=True)
os.makedirs("outputs/charts", exist_ok=True)

# %% Load datasets
sent = pd.read_csv("data/sentiment.csv")
trades = pd.read_csv("data/trades.csv")

print("Sentiment shape:", sent.shape)
print("Trades shape:", trades.shape)

# %% Clean sentiment
sent['date'] = pd.to_datetime(sent['date']).dt.date
sent = sent[['date', 'classification']].drop_duplicates()
sent.rename(columns={'date': 'Date', 'classification': 'Classification'}, inplace=True)

sent['Classification'] = sent['Classification'].replace({
    'Extreme Fear': 'Fear',
    'Extreme Greed': 'Greed'
})
sent = sent[sent['Classification'].isin(['Fear', 'Greed'])]
print("\nSentiment value counts:\n", sent['Classification'].value_counts())

# %% Clean trades
trades['datetime'] = pd.to_datetime(trades['Timestamp IST'], format='%d-%m-%Y %H:%M', errors='coerce')
trades['Date'] = trades['datetime'].dt.date

trades.rename(columns={
    'Account': 'account',
    'Coin': 'symbol',
    'Execution Price': 'price',
    'Size USD': 'size_usd',
    'Size Tokens': 'size_tokens',
    'Side': 'side',
    'Start Position': 'start_pos',
    'Direction': 'direction',
    'Closed PnL': 'pnl',
    'Fee': 'fee'
}, inplace=True)

trades['is_win'] = (trades['pnl'] > 0).astype(int)
trades['is_long'] = trades['side'].str.upper().eq('BUY').astype(int)

print("\nTrades date range:", trades['Date'].min(), "→", trades['Date'].max())
print("Unique accounts:", trades['account'].nunique())

# %% Merge
df = trades.merge(sent, on='Date', how='inner')
print(f"\nAfter merge: {df.shape[0]} trades on Fear/Greed days")
print("Trades per sentiment:\n", df['Classification'].value_counts())

# %% Daily metrics
daily = df.groupby(['Date', 'account', 'Classification']).agg(
    trades=('pnl', 'count'),
    pnl=('pnl', 'sum'),
    win_rate=('is_win', 'mean'),
    avg_size=('size_usd', 'mean'),
    total_volume=('size_usd', 'sum'),
    long_ratio=('is_long', 'mean'),
    total_fees=('fee', 'sum')
).reset_index()

# %% Save
daily.to_csv("outputs/daily_metrics.csv", index=False)
df.to_csv("outputs/merged_trades.csv", index=False)
sent.to_csv("outputs/sentiment_clean.csv", index=False)

print("\n✅ Saved to:", os.path.abspath("outputs"))
print(f"Total trader-days: {len(daily)}")