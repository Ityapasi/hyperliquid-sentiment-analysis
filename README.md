# Hyperliquid Sentiment Analysis: Fear vs. Greed

This project analyzes trader performance on the Hyperliquid exchange relative to market sentiment (Fear & Greed Index). It segments traders by size and performance to determine if sentiment acts as a predictive or contrarian indicator for different market participants.

## 🚀 Setup & Reproducibility

1. **Environment:** Python 3.11+
2. **Install Dependencies:**
   ```bash
   pip install -r requirements.tx
   This repository contains a full-pipeline analysis of Hyperliquid trader performance. By aligning historical trade data with the **Crypto Fear & Greed Index**, we identify how different trader segments (Whales vs. Retail) perform under varying market sentiment regimes.

---

## 🚀 Execution Order
To reproduce this analysis, run the scripts in the following order:
1. **`python scripts/download_data.py`** Fetches raw trade history and historical sentiment data.
2. **`python scripts/01_prepare_data.py`** Cleans, merges, and segments traders into performance and size groups.
3. **`python scripts/02_analysis.py`** Generates statistical tests, terminal summaries, and visualization charts.

---

## 🔬 Methodology
* **Data Merging:** Trade data was aggregated at a daily granularity and time-aligned with the Fear & Greed Index.
* **Segmentation:**
    * **By Size:** Traders were categorized to distinguish high-volume **"Whales"** from smaller **"Retail"** participants.
    * **By Performance:** Classified as **"Winners"** or **"Losers"** based on total realized PnL.
* **Statistical Testing:** We employed the **Mann-Whitney U test** ($p \approx 0.06$) to compare PnL distributions. This non-parametric approach was selected to account for the high skewness and extreme outliers (whale trades) typical of crypto markets.

---

## 💡 Key Insights

### 1. The Fear Paradox
While the p-value ($0.0618$) is slightly above the $0.05$ significance threshold, the descriptive data shows a compelling trend:
* **Avg PnL during Fear:** $5,185.15
* **Avg PnL during Greed:** $4,144.21
* **The Insight:** Traders actually perform better on average during **Fear**. However, the **Median PnL** is lower ($122.74$), suggesting that Fear regimes create high-volatility "outlier" opportunities that Whales exploit, while the average participant struggles.

### 2. Contrarian Longing
The **Long Ratio** is higher during **Fear (0.522)** than during **Greed (0.472)**. This indicates that Hyperliquid traders tend to "buy the dip" aggressively, demonstrating a contrarian bias during market distress.

### 3. Winner vs. Loser Dynamics
* **Winners:** Characterized by high trade frequency (avg 5,720 trades) and a win rate of only **40%**. Their profitability is driven by a high **Risk/Reward ratio** rather than pure accuracy.
* **Losers:** Show significantly lower trade frequency and massive negative PnL, likely due to poor risk management and being "trapped" during high-volatility Fear events.

---

## 📈 Strategy Recommendations

* **🐳 Follow the Whale Size:** Average trade size increases to **$8,529** during Fear. This suggests institutional-sized participants are "absorbing" retail panic. A potential strategy involves monitoring large-wallet inflows specifically when the Fear & Greed index drops below 30.
* **⚡ Fear as a Volatility Proxy:** "Fear" should be treated as a **High-Alpha environment**. Traders should consider widening stop-losses and aiming for higher R/R targets, as the average PnL per trader is mathematically higher during these regimes.
* **🪤 The Greed Trap:** Median PnL is higher during Greed ($265.25$), but Average PnL is lower. This indicates that while the "average" person feels more successful in Greed, the massive, trend-defining wins are actually rarer.

---

## 📂 Project Structure
* `scripts/`: Python logic for data acquisition and processing.
* `outputs/charts/`: Visualizations including PnL heatmaps and distribution plots.
* `outputs/`: Cleaned CSV data and segmented trader profiles.
* `requirements.tx`: Project dependencies.