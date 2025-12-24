
# Quantitative Trading Strategy using Python

## 📌 Project Overview
This project implements a  quantitative trading strategy using real historical market data. 
The objective is to demonstrate a complete quantitative research workflow including data analysis, strategy design, back-testing, and performance evaluation using Python.

The project is designed for students with strong programming and analytical skills, even without prior finance knowledge.

---

## 🛠 Tools & Technologies
- Python
- Pandas
- NumPy
- Matplotlib

---

## 📊 Dataset
- Instrument: NIFTY 50 Index
- Data Source: Yahoo Finance
- Frequency: Daily
- Time Period: Multiple years of historical data

---

## 📈 Strategy Logic
The strategy is based on a **moving average crossover** approach:

- A **short-term moving average** reacts faster to price changes
- A **long-term moving average** reacts slower
- **Buy Signal:** Short-term moving average crosses above long-term moving average
- **Sell Signal:** Short-term moving average crosses below long-term moving average

This rule-based approach allows objective and repeatable decision-making.

---

## 🔁 Back-Testing Methodology
- Simulated trades were executed on historical data
- Strategy returns were compared against market returns
- Transaction decisions were evaluated using past price movements

---

## 📐 Performance Metrics
The strategy was evaluated using:
- Total cumulative returns
- Sharpe ratio (risk-adjusted performance)
- Maximum drawdown (downside risk)

---

## 📉 Visualizations
- Price chart with buy and sell signals
- Comparison of cumulative market vs strategy returns

These visualizations help interpret the effectiveness and risk characteristics of the strategy.

---

## ▶️ How to Run the Project

1. Install dependencies: 
2. Ensure the following files are in the same folder:
- `trading_strategy.py`
- `price_data.csv`
3. Run the script:
python trading_strategy.py

