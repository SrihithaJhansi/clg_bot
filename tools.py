import yfinance as yf
import pandas as pd


def fix_ticker(ticker):
    ticker = ticker.strip().upper()

    mapping = {
        "INFY": "INFY.NS",
        "INFOSYS": "INFY.NS",
        "TCS": "TCS.NS",
        "WIPRO": "WIPRO.NS",
        "RELIANCE": "RELIANCE.NS",
    }

    return mapping.get(ticker, ticker)


def get_stock_price(ticker):
    ticker = fix_ticker(ticker)
    stock = yf.Ticker(ticker)
    data = stock.history(period="1d")

    if data.empty:
        return {"error": f"No data found for {ticker}"}

    return {
        "ticker": ticker,
        "current_price": float(data["Close"].iloc[-1]),
        "previous_close": float(data["Close"].iloc[0])
    }


def get_historical_data(ticker, period="5d"):
    ticker = fix_ticker(ticker)
    stock = yf.Ticker(ticker)
    data = stock.history(period=period)

    return data if not data.empty else pd.DataFrame()


def get_stock_fundamentals(ticker):
    ticker = fix_ticker(ticker)
    stock = yf.Ticker(ticker)
    info = stock.info

    if not info:
        return {"error": f"No fundamentals for {ticker}"}

    return {
        "ticker": ticker,
        "PE_ratio": info.get("trailingPE"),
        "market_cap": info.get("marketCap"),
        "EPS": info.get("trailingEps")
    }


def compare_stocks(tickers):
    result = {}

    for t in tickers:
        t = fix_ticker(t)
        stock = yf.Ticker(t)
        hist = stock.history(period="5d")

        if hist.empty:
            result[t] = "No data"
            continue

        change = ((hist["Close"].iloc[-1] - hist["Close"].iloc[0]) /
                  hist["Close"].iloc[0]) * 100

        result[t] = round(change, 2)

    return result


def get_stock_news(ticker):
    ticker = fix_ticker(ticker)
    stock = yf.Ticker(ticker)
    news = stock.news

    if not news:
        return ["No news found"]

    return [
        {"title": item.get("title"), "publisher": item.get("publisher")}
        for item in news[:5]
    ]