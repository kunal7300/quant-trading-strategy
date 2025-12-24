import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load Data

data = pd.read_csv("price_data.csv")

data['Date'] = pd.to_datetime(data['Date'])
data = data.sort_values('Date')
data.set_index('Date', inplace=True)
data = data[['Close']]
data.dropna(inplace=True)

# Moving Averages

SHORT_WINDOW = 20
LONG_WINDOW = 50

data['Short_MA'] = data['Close'].rolling(SHORT_WINDOW).mean()
data['Long_MA'] = data['Close'].rolling(LONG_WINDOW).mean()

# Trading Signals

data['Signal'] = 0
data.loc[data['Short_MA'] > data['Long_MA'], 'Signal'] = 1
data['Position'] = data['Signal'].diff()


# Backtesting

data['Market_Return'] = data['Close'].pct_change()
data['Strategy_Return'] = data['Market_Return'] * data['Signal'].shift(1)

data['Market_Cumulative'] = (1 + data['Market_Return']).cumprod()
data['Strategy_Cumulative'] = (1 + data['Strategy_Return']).cumprod()

# Performance Metrics

total_return = data['Strategy_Cumulative'].iloc[-1] - 1
sharpe_ratio = (
    data['Strategy_Return'].mean() / data['Strategy_Return'].std()
) * np.sqrt(252)

rolling_max = data['Strategy_Cumulative'].cummax()
drawdown = data['Strategy_Cumulative'] / rolling_max - 1
max_drawdown = drawdown.min()

print("Total Strategy Return:", round(total_return * 100, 2), "%")
print("Sharpe Ratio:", round(sharpe_ratio, 2))
print("Max Drawdown:", round(max_drawdown * 100, 2), "%")

# Visualization

plt.figure(figsize=(12,6))
plt.plot(data['Close'], label='Price')
plt.plot(data['Short_MA'], label='Short MA')
plt.plot(data['Long_MA'], label='Long MA')

plt.scatter(data.index[data['Position'] == 1],
            data['Close'][data['Position'] == 1],
            marker='^', label='Buy')

plt.scatter(data.index[data['Position'] == -1],
            data['Close'][data['Position'] == -1],
            marker='v', label='Sell')

plt.legend()
plt.title("Moving Average Trading Strategy")
plt.show()

plt.figure(figsize=(12,6))
plt.plot(data['Market_Cumulative'], label='Market')
plt.plot(data['Strategy_Cumulative'], label='Strategy')
plt.legend()
plt.title("Cumulative Returns")
plt.show()
