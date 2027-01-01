import yfinance as yf

def check_stock(ticker_symbol, threshold):
    # Fetch data for the ticker
    ticker = yf.Ticker(ticker_symbol)
    
    # Get the most recent price
    data = ticker.history(period="1d")
    current_price = data['Close'].iloc[-1]

    print(f"Checking {ticker_symbol}...")
    print(f"Current Price: ${current_price:.2f}")

    if current_price > threshold:
        print("STATUS: 🟢 Bullish (Price is above threshold)")
    else:
        print("STATUS: 🔴 Bearish (Price is below threshold)")

# SET YOUR TARGETS HERE
target_stock = "AAPL"  # You can change this to any ticker
price_limit = 200.00    # This is your 'logic' limit

if __name__ == "__main__":
    check_stock(target_stock, price_limit)
