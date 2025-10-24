import argparse, os, numpy as np, pandas as pd, networkx as nx, pyarrow as pa, pyarrow.parquet as pq

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--n_nodes", type=int, default=200)
    ap.add_argument("--n_edges", type=int, default=1200)
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)

    # Generate a random geometric graph and convert to directed multigraph
    G = nx.gnm_random_graph(args.n_nodes, args.n_edges)
    edges = []
    rng = np.random.default_rng(123)
    for i, (u, v) in enumerate(G.edges()):
        length = rng.uniform(30, 500)
        speed_limit = rng.choice([30, 40, 50, 60, 70])
        edges.append([i, u, v, length, speed_limit, 2, True, "residential"])
    edges_df = pd.DataFrame(edges, columns=["edge_id","u","v","length_m","speed_limit","lanes","oneway","road_type"])
    edges_df.to_csv(os.path.join(args.out,"edges.csv"), index=False)

    # Synthetic speed time series
    T = 12
    rows = []
    for ts in range(T):
        base = 40 + 10*np.sin(2*np.pi*ts/T)
        for _, row in edges_df.iterrows():
            speed = max(5, np.random.normal(base, 5))
            rows.append([ts, row.edge_id, speed, "sim", 1])
    speeds = pd.DataFrame(rows, columns=["ts","edge_id","speed_kph","source","quality_flag"])
    table = pa.Table.from_pandas(speeds)
    pq.write_table(table, os.path.join(args.out, "speeds.parquet"))
    print(f"Generated toy data at {args.out}")

if __name__ == "__main__":
    main()
