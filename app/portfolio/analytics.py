class PortfolioAnalytics:

    @staticmethod
    def calculate_portfolio_metrics(signal_data):

        signal = signal_data["signal"]

        portfolio_value = 10000

        risk_level = "Medium"

        allocation = 0

        pnl = 0

        if signal == "BUY":
            allocation = 30
            pnl = 250
            risk_level = "Moderate"

        elif signal == "SELL":
            allocation = 0
            pnl = -120
            risk_level = "High"

        else:
            allocation = 10
            pnl = 40
            risk_level = "Low"

        return {
            "portfolio_value": portfolio_value,
            "allocation": allocation,
            "daily_pnl": pnl,
            "risk_level": risk_level
        }