class HybridTradingStrategy:

    @staticmethod
    def generate_signal(df):

        latest = df.iloc[-1]

        signal = "HOLD"
        confidence = 50

        bullish = (
            latest["Close"] > latest["EMA_20"]
            and latest["RSI"] < 70
            and latest["MACD"] > latest["MACD_Signal"]
        )

        bearish = (
            latest["Close"] < latest["EMA_20"]
            and latest["RSI"] > 30
            and latest["MACD"] < latest["MACD_Signal"]
        )

        if bullish:
            signal = "BUY"
            confidence = 80

        elif bearish:
            signal = "SELL"
            confidence = 80

        return {
            "signal": signal,
            "confidence": confidence,
            "price": latest["Close"],
            "rsi": latest["RSI"],
            "ema": latest["EMA_20"],
            "macd": latest["MACD"]
        }