import os

from dotenv import load_dotenv

from openai import OpenAI


# ==========================================
# Load Environment Variables
# ==========================================

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)


class AITradeExplainer:

    @staticmethod
    def local_fallback(signal_data):

        signal = signal_data["signal"]
        rsi = signal_data["rsi"]
        ema = signal_data["ema"]
        macd = signal_data["macd"]
        price = signal_data["price"]

        explanation = f"""
AI Trade Analysis Report
------------------------

Current Signal: {signal}

Market Overview:
- Current Price: {price:.2f}
- RSI: {rsi:.2f}
- EMA 20: {ema:.2f}
- MACD: {macd:.2f}

Analysis:
"""

        if signal == "BUY":

            explanation += """
Bullish momentum detected.
Price remains above EMA 20 while MACD confirms upward momentum.
Market conditions favor potential long opportunities.
"""

        elif signal == "SELL":

            explanation += """
Bearish momentum detected.
Weak price structure and negative momentum suggest downside pressure.
Risk management is recommended before entering positions.
"""

        else:

            explanation += """
Neutral market conditions detected.
Although momentum indicators remain positive, RSI indicates possible overbought conditions.
Waiting for stronger confirmation is advised.
"""

        explanation += """

Risk Assessment:
- Use proper stop loss
- Avoid overleveraging
- Monitor volatility closely
"""

        return explanation

    @staticmethod
    def generate_explanation(signal_data):

        signal = signal_data["signal"]

        rsi = signal_data["rsi"]

        ema = signal_data["ema"]

        macd = signal_data["macd"]

        price = signal_data["price"]

        prompt = f"""
You are a professional AI trading analyst.

Analyze the following market conditions.

Provide:
- market summary
- trading insight
- risk assessment
- suggested trader behavior

Market Data:
- Signal: {signal}
- Current Price: {price:.2f}
- RSI: {rsi:.2f}
- EMA 20: {ema:.2f}
- MACD: {macd:.2f}

Keep the response concise and professional.
"""

        try:

            response = client.chat.completions.create(

                model="gpt-4o-mini",

                messages=[
                    {
                        "role": "system",
                        "content": "You are a professional quantitative trading analyst."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],

                temperature=0.7,

                max_tokens=300
            )

            return response.choices[0].message.content

        except Exception:

            # Fallback mode
            return AITradeExplainer.local_fallback(signal_data)