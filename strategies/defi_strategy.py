"""DeFi: protocol health gates. High risk — strict filters.
"""
def generate_signal(features: dict) -> str:
    risk_score = features.get("protocol_risk_score", 100)
    if risk_score > 30:  # Arbitrary threshold
        return "HOLD"
    return "LONG" if features.get("tvl_stable", False) else "HOLD"
