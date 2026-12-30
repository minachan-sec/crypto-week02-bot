# Harbor Crypto — strategy notes (predicted-crypto-week-02)

## What the score rewards

MPPM(gamma=10) over UTC-day splits punishes variance far harder than it
rewards return: a -2% day costs roughly nine times what a +2% day earns.
Paid places need MPPM > 0 (beat cash par) and rank among ~1,550 entries
for 50 places, so the entry must earn a small, steady excess with tiny
daily swings — not swing for raw profit. One liquidation floors the
score at -100, so leverage stays far below anything liquidatable.

## Candidates considered

1. **Spot buy-and-hold BTC/ETH/SOL basket** — simple, no funding, but
   full beta: a -5% crypto day is a -5% equity day at 1x, fatal under
   gamma=10. Rejected at full size; viable only heavily diluted.
2. **Perp trend following, 1x gross** — captures drift both ways, but
   whipsaw days stack variance. Rejected at 1x.
3. **Funding-carry only** (fade the side paying funding) — steady small
   edge, near-zero beta, but funding on majors is often ~0.001%/h, so
   carry alone may not clear par after spread. Kept as a tilt.
4. **Trend + carry tilt, gross capped 0.60x, per-asset cap 0.25x** —
   drift capture with bounded variance; carry adds a second, mostly
   uncorrelated small edge. **Chosen.**
5. **Mean-reversion scalping** — many fills, spread bleed on a paper
   venue with unknown microstructure; variance per day unpredictable.
   Rejected.
6. **Volatility-targeted trend** — scale gross down when 24h realized
   range is wide. Kept as the revision (below): it directly attacks
   the gamma=10 penalty term.

## Chosen design (v1)

- Universe: BTC/ETH/SOL perpetuals (`<BASE>-PERP.HYPERLIQUID`),
  `asset_class: "crypto"`. Perps allow shorting downtrends, which spot
  cannot; funding is handled by the carry tilt instead of paid blindly.
- Per-asset target fraction of equity:
  `clamp(48h trend/day × 6, ±0.25) + clamp(−funding/h × 1500, ±0.12)`,
  capped ±0.25 per asset, gross capped 0.60 of equity.
- Trend from our own sampled marks (48h), falling back to the venue's
  24h change until 12h of samples exist. Funding/mark from
  Hyperliquid's public `metaAndAssetCtxs` (predicted.gg serves no
  quotes).
- Risk: −0.35% UTC-day stop flattens everything and sits out the day;
  flatten ahead of the deadline lock (2027-01-04T21:30Z, 24 min before
  the 21:54Z close). Gross ≤0.60x keeps liquidation effectively
  impossible (venue cap is 5x).
- Execution: rebalance only beyond a 3%-of-equity band and ≥15 min
  since that asset last traded — clears the ≥10-fill gate without
  churn. Single orders clamped to 24% of equity (venue max 25%).
  Every order tagged `mf1.<commit8>.<n>` with a persistent counter.

## Revision round (v2)

After v1 was written and dry-run, one change was made before any live
order: **volatility scaling**. Each cycle estimates 24h realized
volatility from sampled marks; when it exceeds 4%/day, gross targets
scale down proportionally (floor 0.35x scale). Rationale: gamma=10
prices the worst days, and wide-range days are exactly when a fixed
0.60x gross produces them. The daily stop and caps are unchanged.

## Gates checklist

- Fresh agent created after genesis cutoff, zero pre-window fills.
- Custom display name + custom avatar set before submit, kept.
- Crypto fills only; ≥10 in-window fills via the rebalance band.
- ≥80% orders tagged `mf1.<commit8>.<n>` (bind order excluded).
- PREDICTED.json bind receipt at repo root; main.py copies it to
  /output byte-identically (run twice, diffed).
