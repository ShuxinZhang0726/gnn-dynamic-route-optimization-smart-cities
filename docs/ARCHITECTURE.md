# System Architecture

**Pipeline:** ingest → preprocess → graph-build → train → evaluate → route

- **Data Ingest**: ETL from traffic APIs (speeds, volumes), probe data, and static GTFS/OSM.
- **Preprocess**: map-match, speed smoothing, outlier removal; temporal bucketing (e.g., 5-min bins).
- **Graph Build**: nodes = intersections; edges = directed road segments; features include
  recent speeds, capacity, incidents; temporal edges for sequence models.
- **Models**:
  - Baselines: GCN, GraphSAGE, GAT
  - Temporal: DCRNN-style diffusion convolution on time axis
- **Routing**: compute expected/quantile travel time per edge; run constrained shortest paths
  (e.g., multi-objective Dijkstra with penalties).
