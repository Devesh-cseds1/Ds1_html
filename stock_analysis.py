# Stock Market Data Analysis Using Python
# Company: Tata Consultancy Services (TCS)

import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("===================================")
print("     TCS STOCK MARKET ANALYSIS")
print("===================================")

# Step 1: Download stock market data

print("\nDownloading stock data...")

tcs = yf.Ticker("TCS.NS")
data = tcs.history(period="1y", auto_adjust=True)

# Step 2: Check whether data is available

if data.empty:
    print("No data found. Please check your internet connection.")
else:

    print("\nStock data downloaded successfully!")

    # Step 3: Display first five records

    print("\nFirst five records:")
    print(data.head())

    # Step 4: Find highest and lowest prices

    highest_price = data["High"].max()
    lowest_price = data["Low"].min()

    print("\nHighest Stock Price:")
    print(round(highest_price, 2))

    print("\nLowest Stock Price:")
    print(round(lowest_price, 2))

    # Step 5: Calculate average closing price

    average_price = np.mean(data["Close"])

    print("\nAverage Closing Price:")
    print(round(average_price, 2))

    # Step 6: Calculate daily price change

    data["Daily Change"] = data["Close"].diff()

    # Step 7: Calculate daily percentage return

    data["Daily Return"] = (
        data["Close"].pct_change() * 100
    )

    # Step 8: Calculate 20-day moving average

    data["Moving Average"] = (
        data["Close"].rolling(window=20).mean()
    )

    # Step 9: Display latest stock information

    print("\nLatest Stock Information:")
    print(data[["Close", "Volume", "Moving Average"]].tail())

    # Step 10: Display total trading volume

    total_volume = data["Volume"].sum()

    print("\nTotal Trading Volume:")
    print(total_volume)

    # Step 11: Draw closing price graph

    plt.figure(figsize=(10, 5))

    plt.plot(data.index, data["Close"],
             label="Closing Price")

    plt.title("TCS Stock Closing Price")
    plt.xlabel("Date")
    plt.ylabel("Price (INR)")
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.show()

    # Step 12: Draw moving average graph

    plt.figure(figsize=(10, 5))

    plt.plot(data.index, data["Close"],
             label="Closing Price")

    plt.plot(data.index, data["Moving Average"],
             label="20 Day Moving Average")

    plt.title("TCS Moving Average Analysis")
    plt.xlabel("Date")
    plt.ylabel("Price (INR)")
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.show()

    # Step 13: Draw trading volume graph

    plt.figure(figsize=(10, 5))

    plt.plot(data.index, data["Volume"])

    plt.title("TCS Trading Volume")
    plt.xlabel("Date")
    plt.ylabel("Trading Volume")
    plt.grid(True)

    plt.tight_layout()
    plt.show()

    # Step 14: Save analyzed data

    data.to_csv("TCS_Stock_Data.csv")

    print("\nAnalysis completed successfully!")
    print("Data saved in TCS_Stock_Data.csv")