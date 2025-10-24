# Research Plan

## Hypotheses
1. Temporal GNNs yield lower route travel-time error under peak-hour distribution shifts.
2. Multi-objective loss improves fairness across zones without large latency penalties.

## Datasets
- Public city traffic feeds (speeds), OSM-based road graphs (see `docs/DATA_SCHEMA.md`).

## Experiments
- Compare GCN/GAT/GraphSAGE vs. DCRNN on toy and real graphs.
- Stress tests: incident injection, partial sensor outages.
- Metrics: MAE, RMSE (edge travel time), O/D route error (%), robustness, fairness gap.

## Reproducibility
- Seeds fixed; configs versioned; artifacts hashed; MLflow logging.
