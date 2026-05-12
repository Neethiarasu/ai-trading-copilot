# 📈 AI Trading Copilot Dashboard

AI-assisted algorithmic trading MVP built for the TruBot AI engineering assignment.

This project demonstrates:
- AI-enhanced trading workflows
- automated trading signal generation
- risk management systems
- backtesting and portfolio analytics
- explainable AI trade analysis
- fintech product-oriented dashboard design

---

# 🚀 Features

## ✅ Market Data Ingestion
- Yahoo Finance API integration
- Historical OHLCV market data
- Multi-asset support:
  - AAPL
  - TSLA
  - GOOG
  - MSFT
  - BTC-USD
  - ETH-USD

---

## ✅ Technical Indicators
Implemented indicators:
- EMA 20
- RSI
- MACD
- Daily Returns

---

## ✅ AI-Assisted Trading Signals
Hybrid trading strategy using:
- EMA trend confirmation
- RSI momentum filtering
- MACD crossover logic

Signal outputs:
- BUY
- SELL
- HOLD

Includes:
- confidence scoring
- explainable reasoning
- intelligent trade commentary

---

## ✅ Risk Management System
Risk engine includes:
- stop loss logic
- take profit logic
- trade approval/rejection
- overbought/oversold filtering
- risk level assessment

---

## ✅ Portfolio Analytics
Portfolio dashboard includes:
- portfolio value
- capital allocation
- daily PnL
- risk exposure tracking

---

## ✅ Backtesting Engine
Backtesting system provides:
- cumulative returns
- strategy equity curve
- total return %
- trade count
- win rate %

---

## ✅ AI Insight Engine
Integrated:
- OpenAI GPT workflow
- fallback local AI reasoning system
- explainable trade analysis

The fallback engine ensures reliable operation even without API quota availability.

---

## ✅ Streamlit Dashboard
Interactive dashboard includes:
- candlestick charts
- EMA overlays
- tabs-based layout
- AI insights panel
- backtesting analytics
- market data explorer

---

# 🏗️ System Architecture

```text
Yahoo Finance API
        ↓
Data Pipeline
        ↓
Indicator Engine
        ↓
Trading Strategy Engine
        ↓
Risk Management Layer
        ↓
AI Insight Engine
        ↓
Portfolio Analytics
        ↓
Backtesting Engine
        ↓
Streamlit Dashboard

![architecture_diagram.png](docs/screenshots/architecture_diagram.png)
```

---

# 🧠 AI/ML Approach

This project focuses on AI-assisted decision support rather than predictive high-frequency trading.

The platform combines:
- quantitative technical analysis
- automated signal generation
- AI-generated trade reasoning
- explainable market commentary

AI capabilities include:
- contextual trade explanations
- risk-aware commentary
- fallback AI inference system
- GPT-powered market analysis

---

# 📊 Trading Strategy Logic

## BUY Conditions
- Price > EMA 20
- RSI < 70
- MACD > MACD Signal

## SELL Conditions
- Price < EMA 20
- MACD < MACD Signal

## HOLD Conditions
- Mixed or uncertain market signals

---

# ⚙️ Tech Stack

## Backend
- Python

## Data Processing
- pandas
- numpy

## Data Source
- yfinance

## Visualization
- Streamlit
- Plotly

## AI Integration
- OpenAI API
- Local fallback AI engine

---

# 📂 Project Structure

```text
ai-trading-copilot/
│
├── app/
│   ├── ai/
│   ├── backtesting/
│   ├── dashboard/
│   ├── data_pipeline/
│   ├── portfolio/
│   ├── risk_management/
│   └── strategies/
│
├── docs/
├── tests/
├── main.py
├── requirements.txt
└── README.md
```

---

# 🛠️ Installation & Setup

## 1. Clone Repository

```bash
git clone <your-repo-url>
cd ai-trading-copilot
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create:

```text
.env
```

Add:

```env
OPENAI_API_KEY=your_openai_api_key
```

---

## 5. Run Application

```bash
streamlit run app/dashboard/streamlit_app.py
```

---

# 📸 Dashboard Screenshots

Added screenshots here:
![Overview_DB.png](docs/screenshots/Overview_DB.png)
![Backtesting_DB.png](docs/screenshots/Backtesting_DB.png)
![AI_Insights_DB.png](docs/screenshots/AI_Insights_DB.png)
![Market_data_DB.png](docs/screenshots/Market_data_DB.png)

- Overview Dashboard
- Candlestick Chart
- AI Insights
- Backtesting Performance


---

# 📈 Future Scalability Ideas

Potential future improvements:
- real-time websocket market feeds
- broker API integration
- live paper trading
- sentiment analysis
- FinBERT integration
- reinforcement learning agents
- CrewAI/LangGraph orchestration
- multi-strategy portfolio management

---

# ⚠️ Limitations

This project is:
- an educational MVP
- paper trading only
- not financial advice
- not intended for real-money trading

Current limitations:
- simplified trading logic
- no live brokerage integration
- no real-time execution engine
- no advanced ML forecasting models

---

# 🎥 Demo

Demo video link:
(Add Loom/YouTube link here)

---

# 📄 Assignment Coverage

## Completed Requirements

✅ Trading signal engine  
✅ Paper trading/backtesting  
✅ Portfolio dashboard  
✅ AI-assisted insights/signals  
✅ Risk management logic  
✅ Explainable AI  
✅ Streamlit dashboard  
✅ Product-oriented architecture  

---

# 👨‍💻 Author

Developed as part of the TruBot AI AI-Assisted Trading Platform MVP assignment.