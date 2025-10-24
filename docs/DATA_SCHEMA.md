# Data Schema

## Raw
- `edges.csv`: edge_id, u, v, length_m, speed_limit, lanes, oneway, road_type
- `speeds.parquet`: ts, edge_id, speed_kph, source, quality_flag

## Processed
- `graph.pq` (Parquet): node & edge tables with feature arrays:
  - nodes: node_id, x, y
  - edges: edge_id, u, v, length_m, features: [speed_hist[12], incidents[12], time_of_day]
- See `configs/schema_example.json` for illustrative JSON schema.
