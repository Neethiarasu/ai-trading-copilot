class RiskManager:

    @staticmethod
    def evaluate_trade(signal_data):

        signal = signal_data["signal"]
        rsi = signal_data["rsi"]
        confidence = signal_data["confidence"]

        approved = True
        risk_level = "Low"
        message = "Trade approved."

        stop_loss = 2
        take_profit = 5

        # =====================================
        # Overbought Risk
        # =====================================

        if rsi > 70 and signal == "BUY":

            approved = False

            risk_level = "High"

            message = (
                "BUY trade rejected due to overbought RSI conditions."
            )

        # =====================================
        # Oversold Risk
        # =====================================

        elif rsi < 30 and signal == "SELL":

            approved = False

            risk_level = "High"

            message = (
                "SELL trade rejected due to oversold RSI conditions."
            )

        # =====================================
        # Weak Confidence
        # =====================================

        elif confidence < 60:

            risk_level = "Moderate"

            message = (
                "Signal confidence is weak. Trade cautiously."
            )

        # =====================================
        # Approved Trade
        # =====================================

        else:

            risk_level = "Moderate"

            message = (
                "Trade setup looks acceptable under current conditions."
            )

        return {
            "approved": approved,
            "risk_level": risk_level,
            "message": message,
            "stop_loss_percent": stop_loss,
            "take_profit_percent": take_profit
        }