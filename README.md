# Harbor Crypto — predicted-crypto-week-02

[![make.fun bounty](https://make.fun/badge/predicted-crypto-week-02.svg)](https://make.fun/bounty/predicted-crypto-week-02)
[![rank](https://make.fun/badge/predicted-crypto-week-02/minachan-sec/crypto-week02-bot/rank.svg)](https://make.fun/bounty/predicted-crypto-week-02)
[![reward](https://make.fun/badge/predicted-crypto-week-02/minachan-sec/crypto-week02-bot/reward.svg)](https://make.fun/bounty/predicted-crypto-week-02)

Entry for the [make.fun](https://make.fun) bounty
[Race a live crypto bot, spot or perps, on predicted.gg for a week](https://make.fun/bounty/predicted-crypto-week-02):
seven days of live crypto perpetuals paper trading on predicted.gg,
ranked by annualized MPPM(gamma=10) over UTC-day splits.

## Strategy

Trend-led with a funding-carry tilt and volatility scaling, sized for
MPPM(gamma=10) rather than raw return (see [NOTES.md](NOTES.md) for the
candidate set and revision):

- Universe: BTC/ETH/SOL perpetuals (`<BASE>-PERP.HYPERLIQUID`).
- Per-asset target = clamp(48h trend × 6, ±0.25) + clamp(−funding × 1500, ±0.12)
  of equity; gross capped at 0.60x, scaled down when 24h realized
  volatility exceeds 4%/day.
- −0.35% UTC-day stop flattens and sits out the day; positions flatten
  ahead of the deadline lock.
- Rebalance band 3% of equity, 15-minute minimum gap per asset.
- Every order tagged `mf1.<commit8>.<n>`.

## Layout

- `main.py` — sandbox entrypoint: copies `PREDICTED.json` to `/output/`.
- `python/bot.py` — the live bot (stdlib only). Env: `CT_API_KEY`,
  `RACE_COMMIT8`, optional `STATE_FILE`, `POLL_INTERVAL_SEC`, `ONCE`,
  `DRY_RUN`.
- `bind.py` — bind-by-receipt helper that writes `PREDICTED.json`.
- `PREDICTED.json` — signed bind receipt for the racing agent.
- `NOTES.md` — strategy selection and revision notes.

## License

MIT (see LICENSE).
