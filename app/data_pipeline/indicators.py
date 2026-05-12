from ta.trend import EMAIndicator, MACD
from ta.momentum import RSIIndicator


class IndicatorEngine:

    @staticmethod
    def add_ema(df, window=20):

        ema = EMAIndicator(close=df["Close"], window=window)

        df[f"EMA_{window}"] = ema.ema_indicator()

        return df

    @staticmethod
    def add_rsi(df, window=14):

        rsi = RSIIndicator(close=df["Close"], window=window)

        df["RSI"] = rsi.rsi()

        return df

    @staticmethod
    def add_macd(df):

        macd = MACD(close=df["Close"])

        df["MACD"] = macd.macd()
        df["MACD_Signal"] = macd.macd_signal()

        return df