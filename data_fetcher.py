import yfinance as yf
import pandas as pd

def get_realtime_stock_data(tickers):
    """
    Fetches the latest real-time data for a list of stock tickers.

    Args:
        tickers (list): A list of stock ticker symbols (e.g., ['AAPL', 'GOOGL']).

    Returns:
        dict: A dictionary where keys are the ticker symbols and values are
              pandas DataFrames containing the latest real-time data.
    """
    try:
        # Fetch data for all tickers at once
        data = yf.download(tickers=tickers, period='1d', interval='1m')

        # The yfinance library returns a multi-level index for multiple tickers
        # We'll reformat it into a more usable dictionary of DataFrames
        stock_data = {}
        if isinstance(data.columns, pd.MultiIndex):
            for ticker in tickers:
                stock_data[ticker] = data['Close'][ticker].to_frame().rename(columns={'Close': 'Price'})
        else:
            # Handle the case of a single ticker
            stock_data[tickers[0]] = data['Close'].to_frame().rename(columns={'Close': 'Price'})
            
        return stock_data
    except Exception as e:
        print(f"Error fetching data: {e}")
        return {}

if __name__ == '__main__':
    # Example usage:
    stock_list = ['AAPL', 'GOOGL', 'TSLA']
    realtime_data = get_realtime_stock_data(stock_list)

    if realtime_data:
        for ticker, df in realtime_data.items():
            print(f"--- Real-time data for {ticker} ---")
            print(df.tail())
    else:
        print("No data was fetched.")