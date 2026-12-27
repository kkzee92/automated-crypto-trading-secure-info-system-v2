# Automated Cryptocurrency Trading Information System v2

**Educational and research framework only. Not financial advice. Use at your own risk. Prefer paper trading. Automated trading can lead to total loss of capital.**

Enhanced modular architecture for automated cryptocurrency trading information systems, with comprehensive **cyber and data security architecture**, independent risk controls, and tailored strategies by asset class type (BTC, ETH, Altcoins, Stablecoins, DeFi).

Inspired by security gate patterns and AI-agent harness best practices (e.g., CI gates, permission controls, audit trails).

## Key Principles
- Paper trading / simulation first (no live orders by default)
- Least-privilege API keys (trade + read only; **never withdrawal**)
- Secrets never in code or git (environment variables or secrets manager only)
- Layered security: permissions, IP whitelist, audit logs, encryption, kill switches, zero-trust
- Risk controls completely independent of strategy logic
- Asset-class specific strategies and volatility-adjusted sizing
- Continuous monitoring and anomaly detection

## Architecture Overview
- `security/`: Key management (env-only), audit logging, detailed architecture docs, encryption helpers
- `strategies/`: BTC, ETH, Altcoin, Stablecoin, DeFi specific modules with enhanced indicators
- `data_collectors/`: Public market data ingestion via CCXT (no auth required for public endpoints)
- `core/`: Advanced risk manager (independent gates + kill switch + daily limits), portfolio tracking
- `docs/`: Strategy notes, security details, and threat models
- `main.py`: Entry point for paper-mode signal generation and simulation across asset classes

## Asset Class Strategies (Enhanced)
| Asset Class | Typical Approach | Risk Level | Key Filters | Sizing Notes |
|-------------|------------------|------------|-------------|--------------|
| BTC        | Trend following (dual MA, momentum, RSI) | Medium | Volume, multi-TF, volatility | Moderate, volatility-adjusted |
| ETH        | BTC-aligned + beta adjustment + gas/on-chain filters | Medium-High | BTC trend support | Slightly smaller than BTC |
| Altcoins   | BTC-led filters, relative strength, liquidity checks | High | Min volume, avoid thin books | 20-40% of BTC equivalent |
| Stablecoins| Peg monitoring + selective yield on audited venues | Low | Deviation alerts, protocol score | Minimal exposure |
| DeFi       | Protocol health (TVL, audits, APY vs risk score) | High | On-chain anomalies, IL monitoring | Strict gates, small size |

## Getting Started
1. Clone the repo: `git clone https://github.com/kkzee92/automated-crypto-trading-secure-info-system-v2.git`
2. `pip install -r requirements.txt`
3. Set environment variables only if needed for authenticated endpoints (never commit them)
4. Run in paper mode: `python main.py --paper --asset BTC --symbol BTC/USDT`

See `security/ARCHITECTURE.md`, `docs/STRATEGIES.md`, and individual strategy files for details.

**Disclaimer:** Past performance is not indicative of future results. Crypto markets are highly volatile. This is an educational project. Always paper-trade extensively and never risk capital you cannot afford to lose. No live trading is enabled by default.
