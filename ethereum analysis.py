import pandas as pd
import plotly.graph_objects as go
from pathlib import Path
# --- paths ---
df=pd.read_csv("Portfoliyo/Ethereum Crypto/data/coin_Ethereum.csv")
out_dir=Path(r"Portfoliyo/Ethereum Crypto/Visuals")
out_dir.mkdir(parents=True,exist_ok=True)
print(df.head(10))
print(df.columns)
df["Date"]=pd.to_datetime(df["Date"])
df=df.sort_values("Date")
df=df[["Date","Open","High","Low","Close"]]
# --- plotly candlestick ---
fig=go.Figure(data=[go.Candlestick(
    x=df["Date"],
    open=df["Open"],
    high=df["High"],
    low=df["Low"],
    close=df["Close"]
)])
fig.update_layout(
    title="Ethereum Candlestich (OHLC)",
    xaxis_title="Date",
    yaxis_title="Price (USD)",
    xaxis_rangeslider_visible=False,
     template="plotly_white"
    )
# --- save outputs ---
html_file=out_dir/"eth_candlestick.html"
png_file=out_dir/"eth_candlestick.png"
fig.write_html(str(html_file))
fig.write_image(str(png_file),scale=2)
print("Saved:",html_file)
print("Saved:",png_file)
