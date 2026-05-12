import sys
from pathlib import Path

# ==========================================
# Add Project Root To Python Path
# ==========================================

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(ROOT_DIR))

# ==========================================
# Imports
# ==========================================

import streamlit as st
import plotly.graph_objects as go

from app.data_pipeline.ingestion import MarketDataFetcher
from app.data_pipeline.preprocessing import DataPreprocessor
from app.data_pipeline.indicators import IndicatorEngine

from app.strategies.hybrid_strategy import HybridTradingStrategy

from app.ai.llm_explainer import AITradeExplainer

from app.portfolio.analytics import PortfolioAnalytics

from app.backtesting.backtest_engine import BacktestEngine

from app.risk_management.risk_manager import RiskManager


# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="AI Trading Copilot",
    layout="wide"
)

st.title("📈 AI Trading Copilot Dashboard")


# ==========================================
# Sidebar
# ==========================================

st.sidebar.header("⚙️ Trading Settings")

symbol = st.sidebar.selectbox(
    "Select Asset",
    ["AAPL", "TSLA", "MSFT", "GOOG", "BTC-USD", "ETH-USD"]
)

period = st.sidebar.selectbox(
    "Select Period",
    ["3mo", "6mo", "1y"]
)

show_ema = st.sidebar.checkbox("Show EMA 20", value=True)

refresh = st.sidebar.button("🔄 Refresh Analysis")


# ==========================================
# Loading Spinner
# ==========================================

with st.spinner("Analyzing market conditions..."):

    # ==========================================
    # Fetch Market Data
    # ==========================================

    fetcher = MarketDataFetcher(
        symbol=symbol,
        period=period,
        interval="1d"
    )

    df = fetcher.fetch_data()

    df = DataPreprocessor.clean_data(df)

    df = DataPreprocessor.add_returns(df)

    df = IndicatorEngine.add_ema(df)

    df = IndicatorEngine.add_rsi(df)

    df = IndicatorEngine.add_macd(df)

    # ==========================================
    # Generate Trading Signal
    # ==========================================

    signal_data = HybridTradingStrategy.generate_signal(df)

    risk_data = RiskManager.evaluate_trade(signal_data)

    portfolio_data = PortfolioAnalytics.calculate_portfolio_metrics(signal_data)

    backtest_results = BacktestEngine.run_backtest(df)

    explanation = AITradeExplainer.generate_explanation(signal_data)


# ==========================================
# Signal Color Logic
# ==========================================

signal = signal_data["signal"]

if signal == "BUY":
    signal_color = "🟢"

elif signal == "SELL":
    signal_color = "🔴"

else:
    signal_color = "🟡"


# ==========================================
# Tabs Layout
# ==========================================

tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Overview",
    "📉 Backtesting",
    "🤖 AI Insights",
    "📋 Market Data"
])


# ==========================================
# TAB 1 — Overview
# ==========================================

with tab1:

    st.subheader("📊 Trading Signal Metrics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Signal",
        f"{signal_color} {signal}"
    )

    col2.metric(
        "Confidence",
        f"{signal_data['confidence']}%"
    )

    col3.metric(
        "Current Price",
        f"${signal_data['price']:.2f}"
    )

    col4.metric(
        "RSI",
        f"{signal_data['rsi']:.2f}"
    )

    # ==========================================
    # Risk Management
    # ==========================================

    st.subheader("🛡️ Risk Management")

    r1, r2, r3, r4 = st.columns(4)

    r1.metric(
        "Trade Approved",
        "YES" if risk_data["approved"] else "NO"
    )

    r2.metric(
        "Risk Level",
        risk_data["risk_level"]
    )

    r3.metric(
        "Stop Loss",
        f"{risk_data['stop_loss_percent']}%"
    )

    r4.metric(
        "Take Profit",
        f"{risk_data['take_profit_percent']}%"
    )

    st.warning(risk_data["message"])

    # ==========================================
    # Portfolio Analytics
    # ==========================================

    st.subheader("💼 Portfolio Analytics")

    p1, p2, p3, p4 = st.columns(4)

    p1.metric(
        "Portfolio Value",
        f"${portfolio_data['portfolio_value']}"
    )

    p2.metric(
        "Capital Allocation",
        f"{portfolio_data['allocation']}%"
    )

    p3.metric(
        "Daily PnL",
        f"${portfolio_data['daily_pnl']}"
    )

    p4.metric(
        "Risk Level",
        portfolio_data["risk_level"]
    )

    # ==========================================
    # Candlestick Chart
    # ==========================================

    st.subheader(f"📈 {symbol} Candlestick Chart")

    candle_fig = go.Figure()

    candle_fig.add_trace(
        go.Candlestick(
            x=df["Date"],
            open=df["Open"],
            high=df["High"],
            low=df["Low"],
            close=df["Close"],
            name="Candlestick"
        )
    )

    if show_ema:

        candle_fig.add_trace(
            go.Scatter(
                x=df["Date"],
                y=df["EMA_20"],
                mode="lines",
                name="EMA 20"
            )
        )

    candle_fig.update_layout(
        height=600,
        template="plotly_dark",
        xaxis_title="Date",
        yaxis_title="Price"
    )

    st.plotly_chart(candle_fig, use_container_width=True)


# ==========================================
# TAB 2 — Backtesting
# ==========================================

with tab2:

    st.subheader("📉 Backtesting Performance")

    b1, b2, b3 = st.columns(3)

    b1.metric(
        "Total Return",
        f"{backtest_results['total_return']}%"
    )

    b2.metric(
        "Trade Count",
        backtest_results["trade_count"]
    )

    b3.metric(
        "Win Rate",
        f"{backtest_results['win_rate']}%"
    )

    # ==========================================
    # Equity Curve
    # ==========================================

    st.subheader("📊 Strategy Equity Curve")

    equity_fig = go.Figure()

    equity_fig.add_trace(
        go.Scatter(
            x=backtest_results["df"]["Date"],
            y=backtest_results["df"]["Cumulative_Return"],
            mode="lines",
            name="Equity Curve"
        )
    )

    equity_fig.update_layout(
        height=500,
        template="plotly_dark",
        xaxis_title="Date",
        yaxis_title="Growth"
    )

    st.plotly_chart(equity_fig, use_container_width=True)


# ==========================================
# TAB 3 — AI Insights
# ==========================================

with tab3:

    st.subheader("🤖 AI Trade Analysis")

    st.info(explanation)


# ==========================================
# TAB 4 — Market Data
# ==========================================

with tab4:

    st.subheader("📋 Processed Market Data")

    st.dataframe(df.tail(30))