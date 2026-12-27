"""Altcoin strategy: BTC-led filter + relative strength. High risk.
"""
def generate_signal(features: dict) -> str:
    # Only consider if BTC is in uptrend (placeholder)
    btc_trend = features.get("btc_trend", "NEUTRAL")
    if btc_trend != "UP":
        return "HOLD"
    # Relative strength check (placeholder)
    return "LONG" if features.get("rel_strength", 1.0) > 1.05 else "HOLD"
