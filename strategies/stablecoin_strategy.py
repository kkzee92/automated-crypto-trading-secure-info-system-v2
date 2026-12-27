"""Stablecoin: peg monitoring primarily.
"""
def generate_signal(features: dict) -> str:
    peg_deviation = features.get("peg_deviation", 0.0)
    if abs(peg_deviation) > 0.5:
        return "ALERT"  # Not a trade signal
    return "HOLD"
