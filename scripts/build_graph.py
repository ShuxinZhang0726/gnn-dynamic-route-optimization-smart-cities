import argparse, os, numpy as np, pandas as pd, pyarrow as pa, pyarrow.parquet as pq

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    edges = pd.read_csv(os.path.join(args.inp,"edges.csv"))
    speeds = pq.read_table(os.path.join(args.inp,"speeds.parquet")).to_pandas()

    # Build simple processed graph table with features: speed_hist[12]
    T = speeds["ts"].max()+1
    features = []
    for eid, grp in speeds.groupby("edge_id"):
        hist = np.zeros(T, dtype=np.float32)
        hist[grp["ts"].values] = grp["speed_kph"].values
        features.append(hist.tolist())
    edges = edges.sort_values("edge_id").reset_index(drop=True)
    edges["features"] = features[:len(edges)]

    table = pa.Table.from_pandas(edges)
    pq.write_table(table, args.out)
    print(f"Wrote processed graph to {args.out}")

if __name__ == "__main__":
    main()
