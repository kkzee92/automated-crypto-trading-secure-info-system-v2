"""BTC strategy sketch: dual MA trend + momentum confirmation.
Educational placeholder — expand with proper backtesting.
"""
def generate_signal(features: dict) -> str:
    close = features.get("close", 0)
    ma50 = features.get("ma50", close)
    ma200 = features.get("ma200", close)
    rsi = features.get("rsi", 50)  # Placeholder

    if ma50 > ma200 and close > ma50 and rsi < 70:
        return "LONG"
    elif ma50 < ma200 and close < ma50 and rsi > 30:
        return "SHORT"
    return "HOLD"
