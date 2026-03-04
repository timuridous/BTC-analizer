import yfinance as yf
import pandas as pd
import numpy as np


def read_dates(filename: str):
    try:
        with open(filename, "r") as f:
            lines = f.readlines()

        if len(lines) < 2:
            raise ValueError("Файл dates.txt має містити 2 рядки з датами.")

        start_date = lines[0].strip()
        end_date = lines[1].strip()

        return start_date, end_date

    except FileNotFoundError:
        print("❌ Файл dates.txt не знайдено.")
        return None, None


def analyze_btc(start_date: str, end_date: str):
    btc = yf.download("BTC-USD", start=start_date, end=end_date, progress=False)

    if btc.empty:
        print("❌ Немає даних для цього періоду")
        return

    # Беремо колонку Close гарантовано як Series
    close_prices = btc["Close"].squeeze()

    start_price = float(close_prices.iloc[0])
    end_price = float(close_prices.iloc[-1])

    percent_change = (end_price - start_price) / start_price * 100
    log_return = np.log(end_price / start_price)

    print("\n📊 BTC PRICE ANALYSIS")
    print(f"Period: {start_date} → {end_date}")
    print(f"Start price: ${start_price:,.2f}")
    print(f"End price:   ${end_price:,.2f}")
    print(f"Price change: {percent_change:.2f}%")
    print(f"Log return:   {log_return:.4f}")

if __name__ == "__main__":
    start_date, end_date = read_dates("dates.txt")

    if start_date and end_date:
        analyze_btc(start_date, end_date)