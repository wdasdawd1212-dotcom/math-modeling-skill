# Forecast-then-optimize operations

Use this family when uncertain future demand, price, load, arrival, or supply must be forecast before pricing, replenishment, inventory, scheduling, or capacity decisions.

## Required workflow

1. Define decision time, forecast horizon, lead time, service level, inventory state, and information available at each timestamp.
2. Reconstruct a leakage-safe panel and mark stockouts, censoring, promotions, holidays, and regime changes.
3. Establish seasonal-naive and simple statistical forecasts before complex models.
4. Evaluate forecasts with rolling-origin backtests at the actual decision horizon.
5. Produce scenarios or predictive intervals, not only point forecasts.
6. Formulate the downstream decision with costs, capacity, balance equations, and service constraints.
7. Backtest the complete policy against simple replenishment/pricing rules and stress forecast error.

## Mandatory gates

- **Timing gate:** every feature is available before the decision timestamp.
- **Baseline gate:** beat or explain failure to beat seasonal-naive and moving-average baselines.
- **Backtest gate:** use rolling-origin evaluation over multiple operating periods.
- **Censoring gate:** distinguish zero demand from zero observed sales due to stockout.
- **Decision gate:** assess profit, waste, shortage, or service level, not forecast error alone.
- **Causality gate:** do not interpret price-demand association as a causal elasticity without identification.

## Preferred evidence

Save forecast-origin tables, horizon-specific errors, interval coverage, policy traces, inventory balance checks, cost decomposition, and stress tests over demand and lead-time errors.

## Corpus anchors

- P04 ranks suppliers and plans ordering/transport under uncertain deliveries.
- P08 forecasts vegetable demand and links it to pricing and replenishment.

When integrality, multi-period coupling, or explicit uncertainty sets dominate the final decision, also load [robust-allocation.md](robust-allocation.md).
