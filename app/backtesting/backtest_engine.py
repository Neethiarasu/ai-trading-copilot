import pandas as pd


class BacktestEngine:

    @staticmethod
    def run_backtest(df):

        df = df.copy()

        # Generate positions
        df["Position"] = 0

        buy_condition = (
            (df["Close"] > df["EMA_20"]) &
            (df["RSI"] < 70) &
            (df["MACD"] > df["MACD_Signal"])
        )

        sell_condition = (
            (df["Close"] < df["EMA_20"]) &
            (df["MACD"] < df["MACD_Signal"])
        )

        df.loc[buy_condition, "Position"] = 1
        df.loc[sell_condition, "Position"] = -1

        # Strategy returns
        df["Strategy_Return"] = (
            df["Position"].shift(1) * df["Daily_Return"]
        )

        df["Cumulative_Return"] = (
            1 + df["Strategy_Return"]
        ).cumprod()

        total_return = (
            df["Cumulative_Return"].iloc[-1] - 1
        ) * 100

        trade_count = (
            df["Position"].diff().abs().sum()
        )

        win_rate = (
            (df["Strategy_Return"] > 0).mean()
        ) * 100

        return {
            "df": df,
            "total_return": round(total_return, 2),
            "trade_count": int(trade_count),
            "win_rate": round(win_rate, 2)
        }