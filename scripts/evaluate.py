import argparse, json, numpy as np, pyarrow.parquet as pq, torch
from gnnroute.models import build_model
from gnnroute.utils import set_seed

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--graph", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()
    set_seed(args.seed)

    table = pq.read_table(args.graph).to_pandas()
    X = np.stack(table["features"].to_numpy()).astype("float32")
    y_true = (table["length_m"] / np.maximum(1e-3, X.mean(axis=1))).values

    model = build_model("GAT", X.shape[1], 64)  # architecture must match training config
    model.load_state_dict(torch.load(args.model, map_location="cpu"))
    model.eval()
    with torch.no_grad():
        y_pred = model(torch.tensor(X)).numpy().squeeze()

    mae = float(np.mean(np.abs(y_true - y_pred)))
    rmse = float(np.sqrt(np.mean((y_true - y_pred)**2)))
    print(json.dumps({"MAE": mae, "RMSE": rmse}, indent=2))

if __name__ == "__main__":
    main()
