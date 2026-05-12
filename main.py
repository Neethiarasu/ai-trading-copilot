from app.data_pipeline.ingestion import MarketDataFetcher
from app.data_pipeline.preprocessing import DataPreprocessor
from app.data_pipeline.indicators import IndicatorEngine
from app.strategies.hybrid_strategy import HybridTradingStrategy
from app.ai.llm_explainer import AITradeExplainer


def main():

    # ==============================
    # Fetch Market Data
    # ==============================

    fetcher = MarketDataFetcher(
        symbol="AAPL",
        period="6mo",
        interval="1d"
    )

    df = fetcher.fetch_data()

    print("\n===== Raw Market Data =====")
    print(df.head())

    # ==============================
    # Data Preprocessing
    # ==============================

    df = DataPreprocessor.clean_data(df)

    df = DataPreprocessor.add_returns(df)

    # ==============================
    # Technical Indicators
    # ==============================

    df = IndicatorEngine.add_ema(df)

    df = IndicatorEngine.add_rsi(df)

    df = IndicatorEngine.add_macd(df)

    print("\n===== Processed Market Data =====")
    print(df.tail())

    # ==============================
    # Generate Trading Signal
    # ==============================

    result = HybridTradingStrategy.generate_signal(df)

    print("\n===== AI Trading Signal =====")

    print(f"Signal        : {result['signal']}")

    print(f"Confidence    : {result['confidence']}%")

    print(f"Current Price : {result['price']:.2f}")

    print(f"RSI           : {result['rsi']:.2f}")

    print(f"EMA 20        : {result['ema']:.2f}")

    print(f"MACD          : {result['macd']:.2f}")

    # ==============================
    # AI Trade Explanation
    # ==============================

    explanation = AITradeExplainer.generate_explanation(result)

    print("\n===== AI Trade Explanation =====")

    print(explanation)


if __name__ == "__main__":
    main()