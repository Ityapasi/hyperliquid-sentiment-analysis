# %% Imports
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import mannwhitneyu
import os

# Force working directory to project root
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
print("Working directory:", os.getcwd())

sns.set_style("whitegrid")

# %% Load data
daily = pd.read_csv("outputs/daily_metrics.csv")
df = pd.read_csv("outputs/merged_trades.csv")

# %% Part B1: Performance comparison
summary = daily.groupby('Classification').agg(
    avg_pnl=('pnl', 'mean'),
    median_pnl=('pnl', 'median'),
    win_rate=('win_rate', 'mean'),
    avg_trades_per_day=('trades', 'mean'),
    avg_size=('avg_size', 'mean'),
    long_ratio=('long_ratio', 'mean')
).round(3)

print("=" * 60)
print("FEAR vs GREED — Daily Trader Performance")
print("=" * 60)
print(summary)
summary.to_csv("outputs/sentiment_summary.csv")

# %% Statistical test
fear_pnl = daily[daily.Classification == 'Fear']['pnl']
greed_pnl = daily[daily.Classification == 'Greed']['pnl']
stat, p = mannwhitneyu(fear_pnl, greed_pnl, alternative='two-sided')
print(f"\nMann-Whitney U test: stat={stat:.2f}, p-value={p:.4f}")
print("→ Significant difference" if p < 0.05 else "→ No significant difference")

# %% Chart 1: PnL Boxplot
plt.figure(figsize=(10, 5))
sns.boxplot(data=daily, x='Classification', y='pnl', showfliers=False,
            palette={'Fear': '#e74c3c', 'Greed': '#2ecc71'})
plt.title("Daily PnL per Trader: Fear vs Greed", fontsize=14)
plt.ylabel("Daily PnL (USD)")
plt.tight_layout()
plt.savefig("outputs/charts/01_pnl_boxplot.png", dpi=150)
plt.show()

# %% Chart 2: Behavior comparison
fig, axes = plt.subplots(1, 3, figsize=(15, 4))
summary['avg_trades_per_day'].plot(kind='bar', ax=axes[0],
    color=['#e74c3c', '#2ecc71'], title='Avg Trades per Day')
summary['avg_size'].plot(kind='bar', ax=axes[1],
    color=['#e74c3c', '#2ecc71'], title='Avg Trade Size (USD)')
summary['long_ratio'].plot(kind='bar', ax=axes[2],
    color=['#e74c3c', '#2ecc71'], title='Long Ratio')
for ax in axes:
    ax.set_xlabel('')
    plt.setp(ax.get_xticklabels(), rotation=0)
plt.tight_layout()
plt.savefig("outputs/charts/02_behavior.png", dpi=150)
plt.show()

# %% Chart 3: Win rate
plt.figure(figsize=(8, 5))
summary['win_rate'].plot(kind='bar', color=['#e74c3c', '#2ecc71'])
plt.title("Average Win Rate: Fear vs Greed", fontsize=14)
plt.ylabel("Win Rate")
plt.xticks(rotation=0)
plt.axhline(0.5, ls='--', color='gray', label='50%')
plt.legend()
plt.tight_layout()
plt.savefig("outputs/charts/03_winrate.png", dpi=150)
plt.show()

# %% Part B2: Trader Segmentation
prof = df.groupby('account').agg(
    total_trades=('pnl', 'count'),
    total_pnl=('pnl', 'sum'),
    win_rate=('is_win', 'mean'),
    avg_size=('size_usd', 'mean')
).reset_index()

prof['size_group'] = pd.qcut(prof['avg_size'], 2,
    labels=['Small Size', 'Large Size'], duplicates='drop')
prof['freq_group'] = pd.qcut(prof['total_trades'], 2,
    labels=['Infrequent', 'Frequent'], duplicates='drop')
prof['perf_group'] = np.where(prof['total_pnl'] > 0, 'Winner', 'Loser')

print("\n" + "=" * 60)
print("TRADER SEGMENTS")
print("=" * 60)
print(prof.groupby('perf_group').agg(
    count=('account', 'count'),
    avg_pnl=('total_pnl', 'mean'),
    avg_trades=('total_trades', 'mean'),
    avg_win_rate=('win_rate', 'mean')
).round(2))

# %% Chart 4: Segment heatmap
seg = daily.merge(prof[['account', 'size_group', 'freq_group', 'perf_group']], on='account')

plt.figure(figsize=(8, 5))
pivot = seg.groupby(['perf_group', 'Classification'])['pnl'].mean().unstack()
sns.heatmap(pivot, annot=True, cmap='RdYlGn', fmt='.2f', center=0)
plt.title("Avg Daily PnL: Trader Segment × Sentiment", fontsize=13)
plt.tight_layout()
plt.savefig("outputs/charts/04_segment_heatmap.png", dpi=150)
plt.show()

# %% Chart 5: Size group × Sentiment
plt.figure(figsize=(9, 5))
size_sent = seg.groupby(['size_group', 'Classification'])['pnl'].mean().unstack()
size_sent.plot(kind='bar', color=['#e74c3c', '#2ecc71'])
plt.title("Avg Daily PnL by Trade Size Group & Sentiment")
plt.ylabel("Avg Daily PnL")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/charts/05_size_sentiment.png", dpi=150)
plt.show()

# %% Chart 6: Cumulative PnL over time
daily_total = daily.groupby(['Date', 'Classification'])['pnl'].sum().reset_index()
daily_total['Date'] = pd.to_datetime(daily_total['Date'])
daily_total = daily_total.sort_values('Date')
daily_total['cum_pnl'] = daily_total['pnl'].cumsum()

plt.figure(figsize=(12, 5))
for label, color in [('Fear', '#e74c3c'), ('Greed', '#2ecc71')]:
    mask = daily_total['Classification'] == label
    plt.scatter(daily_total[mask]['Date'], daily_total[mask]['pnl'],
                c=color, label=label, alpha=0.6, s=20)
plt.plot(daily_total['Date'], daily_total['cum_pnl'], color='black',
         label='Cumulative PnL', linewidth=2)
plt.title("Daily PnL (dots) & Cumulative PnL (line)")
plt.ylabel("PnL (USD)")
plt.legend()
plt.tight_layout()
plt.savefig("outputs/charts/06_cumulative.png", dpi=150)
plt.show()

# %% Save profiles
prof.to_csv("outputs/trader_profiles.csv", index=False)
seg.to_csv("outputs/segmented_daily.csv", index=False)

print("\n✅ Analysis complete! Check outputs/charts/")
print(f"Total charts saved: 6")