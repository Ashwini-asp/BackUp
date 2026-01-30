import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
import numpy as np

dat = yf.Ticker("MSFT")
# print(dat.info)
hist = dat.history(period='180d')
hist.to_csv("history_data.csv")
hist['MA9'] = hist['Close'].rolling(window=9).mean()
hist['MA21'] = hist['Close'].rolling(window=21).mean()
hist["up_trend"] = hist["MA9"] > hist["MA21"]
hist["down_trend"] = hist["MA9"] < hist["MA21"]
hist["downcross"] = np.where((hist["down_trend"] == True) & (hist["down_trend"].shift(1) == False), hist["Close"], np.nan)  # Changed to np.nan
hist["upcross"] = np.where((hist["up_trend"] == True) & (hist["up_trend"].shift(1) == False), hist["Close"], np.nan)  # Changed to np.nan
hist.to_csv("history_data_with_indicators.csv")

indicators_data = pd.read_csv("history_data_with_indicators.csv")
fig = go.Figure()
fig.add_trace(go.Scatter(x=indicators_data['Date'], y=indicators_data['Close'], mode='lines', name='Close Price'))  # Changed to Date column
fig.add_trace(go.Scatter(x=indicators_data['Date'], y=indicators_data['MA9'], mode='lines', name='MA9'))  # Changed to Date column
fig.add_trace(go.Scatter(x=indicators_data['Date'], y=indicators_data['MA21'], mode='lines', name='MA21'))  # Changed to Date column
fig.add_trace(go.Scatter(x=indicators_data['Date'], y=indicators_data['upcross'], mode='markers', marker=dict(size=15, color='Green'), name='Upcross'))  # Changed to Date column
fig.add_trace(go.Scatter(x=indicators_data['Date'], y=indicators_data['downcross'], mode='markers', marker=dict(size=15, color='Red'), name='Downcross'))  # Changed to Date column
fig.update_layout(title='MSFT Close Price with MA9 and MA21', xaxis_title='Date', yaxis_title='Price')
#fig.show()
#calculater profit and loss
total_profit_loss = 0
for i in range(1, len(hist)):
    if not np.isnan(hist["upcross"].iloc[i]):
        buy_price = hist["upcross"].iloc[i]
        for j in range(i+1, len(hist)):
            if not np.isnan(hist["downcross"].iloc[j]):
                sell_price = hist["downcross"].iloc[j]
                profit_loss = sell_price - buy_price
                total_profit_loss = total_profit_loss + profit_loss
                print(f"Buy on {hist.index[i].date()} at {buy_price:.2f}, Sell on {hist.index[j].date()} at {sell_price:.2f}, Profit/Loss: {profit_loss:.2f}")
                break
print(total_profit_loss)