import argparse, numpy as np, pandas as pd, pyarrow.parquet as pq, torch, networkx as nx
from gnnroute.models import build_model

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--graph", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--od", required=True, help="CSV with columns origin,destination")
    args = ap.parse_args()

    edges = pq.read_table(args.graph).to_pandas()
    n = max(edges["u"].max(), edges["v"].max()) + 1
    G = nx.DiGraph()
    G.add_nodes_from(range(n))
    for _, r in edges.iterrows():
        G.add_edge(int(r.u), int(r.v), length=float(r.length_m), features=np.array(r.features, dtype=np.float32))

    model = build_model("GAT", len(edges.iloc[0].features), 64)
    model.load_state_dict(torch.load(args.model, map_location="cpu"))
    model.eval()

    def edge_cost(u, v, d):
        with torch.no_grad():
            x = torch.tensor(d["features"]).unsqueeze(0)
            tt = model(x).item()
        return max(1e-3, tt)

    od = pd.read_csv(args.od)
    for _, row in od.iterrows():
        path = nx.shortest_path(G, row.origin, row.destination, weight=edge_cost, method="dijkstra")
        print(f"O/D {row.origin}->{row.destination}: path_len={len(path)} path={path}")

if __name__ == "__main__":
    main()
