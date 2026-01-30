import yfinance as yf
import plotly.express as px
import pandas as pd
import numpy as np
import plotly.graph_objects as go

def run():
    dat = yf.Ticker("RELIANCE.NS")
    # Fetch data up to the most recent date
    hist = dat.history(period="180d")

    # 1. Moving Averages
    hist['MA9'] = hist['Close'].rolling(window=9).mean()
    hist['MA21'] = hist['Close'].rolling(window=21).mean()
    
    # 2. Identify Crossovers using explicit columns
    hist['uptrend'] = np.where(hist['MA9'] > hist['MA21'], 1, 0)
    hist['upcross'] = np.where((hist['uptrend'] == 1) & (hist['uptrend'].shift(1) == 0), 1, 0)
    hist['downcross'] = np.where((hist['uptrend'] == 0) & (hist['uptrend'].shift(1) == 1), 1, 0)

    hist = hist.reset_index()

    # 3. Calculate Trade Statistics
    buy_prices = hist[hist['upcross'] == 1]['Close'].values
    sell_prices = hist[hist['downcross'] == 1]['Close'].values

    hist.to_csv("data1.csv")

    # Align buy/sell arrays (ensure every buy has a sell)
    min_len = min(len(buy_prices), len(sell_prices))
    trades_df = pd.DataFrame({
        'Buy Price': buy_prices[:min_len],
        'Sell Price': sell_prices[:min_len]
    })
    
    trades_df['P&L'] = trades_df['Sell Price'] - trades_df['Buy Price']

    # Statistics Summary
    total_trades = min_len
    winning_trades = trades_df[trades_df['P&L'] > 0].shape[0]
    losing_trades = trades_df[trades_df['P&L'] < 0].shape[0]
    total_profit = trades_df[trades_df['P&L'] > 0]['P&L'].sum()
    total_loss = abs(trades_df[trades_df['P&L'] < 0]['P&L'].sum())
    net_pnl = trades_df['P&L'].sum()
    
    # 4. Visualization
    fig = px.line(hist, x='Date', y=['Close', 'MA9', 'MA21'], 
                  title=f'Reliance - Net P&L: ₹{net_pnl:.2f} | Trades: {total_trades}',
                  labels={'value': 'Price (INR)', 'variable': 'Metric'})

    # Upcross markers (Green)
    up = hist[hist['upcross'] == 1]
    fig.add_trace(go.Scatter(x=up['Date'], y=up['Close'], mode='markers', name='Buy (Upcross)',
                             marker=dict(symbol='triangle-up', size=12, color='#00ff00')))

    # Downcross markers (Red)
    down = hist[hist['downcross'] == 1]
    fig.add_trace(go.Scatter(x=down['Date'], y=down['Close'], mode='markers', name='Sell (Downcross)',
                             marker=dict(symbol='triangle-down', size=12, color='#ff0000')))

    fig.update_layout(plot_bgcolor='black', paper_bgcolor='black', font_color='white')
    fig.show()

    # 5. Print Detailed Summary
    print("\n--- Trading Strategy Summary (Last 180 Days) ---")
    print(f"Total Number of Trades: {total_trades}")
    print(f"Winning Trades: {winning_trades}")
    print(f"Losing Trades: {losing_trades}")
    print(f"Total Gross Profit: ₹{total_profit:.2f}")
    print(f"Total Gross Loss:   ₹{total_loss:.2f}")
    print(f"Net Profit/Loss:    ₹{net_pnl:.2f}")

run()
