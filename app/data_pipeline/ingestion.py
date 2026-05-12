import yfinance as yf
import pandas as pd


class MarketDataFetcher:

    def __init__(self, symbol="AAPL", period="6mo", interval="1d"):
        self.symbol = symbol
        self.period = period
        self.interval = interval

    def fetch_data(self):

        df = yf.download(
            tickers=self.symbol,
            period=self.period,
            interval=self.interval,
            auto_adjust=True
        )

        # Flatten multi-index columns
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        # Remove column index name
        df.columns.name = None

        df.reset_index(inplace=True)

        return df


if __name__ == "__main__":

    fetcher = MarketDataFetcher()

    data = fetcher.fetch_data()

    print(data.head())