import yfinance as yf
import plotly.graph_objects as pg
import pandas as pd 
import numpy as np 

dat = yf.Ticker("MSFT")

print(dat.info)

# Historical data
hist = dat.history(period='180d')

hist["MA9"] = hist["Close"].rolling(9).mean()
hist["MA21"] = hist["Close"].rolling(21).mean()


# Plot
fig = pg.Figure()
fig.add_trace(pg.Scatter(x=hist.index,y=hist["Close"],mode="lines",name="Close Price"))
fig.add_trace(pg.Scatter(x=hist.index,y=hist["MA9"],mode="lines",name="MA 9"))
fig.add_trace(pg.Scatter(x=hist.index,y=hist["MA21"],mode="lines",name="MA 21"))
fig.update_layout(title="MSFT Price with Moving Averages",xaxis_title="Date",yaxis_title="Price (USD)")
fig.show()
