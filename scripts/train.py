import argparse, os, yaml, torch, numpy as np, pandas as pd, pyarrow.parquet as pq
from torch.utils.data import Dataset, DataLoader
from gnnroute.models import build_model
from gnnroute.utils import set_seed, save_artifacts

class EdgeDataset(Dataset):
    def __init__(self, table):
        df = table.to_pandas()
        X = np.stack(df["features"].to_numpy())
        y = (df["length_m"].to_numpy() / np.maximum(1e-3, X.mean(axis=1)))  # crude travel time proxy
        self.X = torch.tensor(X, dtype=torch.float32)
        self.y = torch.tensor(y, dtype=torch.float32).unsqueeze(-1)

    def __len__(self): return len(self.y)
    def __getitem__(self, i): return self.X[i], self.y[i]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    args = ap.parse_args()
    cfg = yaml.safe_load(open(args.config))

    set_seed(cfg["seed"])

    table = pq.read_table(cfg["data"]["graph_path"])
    ds = EdgeDataset(table)
    dl = DataLoader(ds, batch_size=cfg["training"]["batch_size"], shuffle=True)

    model = build_model(cfg["model"]["name"], ds.X.shape[1], cfg["model"].get("hidden_dim",64))
    opt = torch.optim.Adam(model.parameters(), lr=cfg["training"]["lr"])
    loss_fn = torch.nn.MSELoss()

    model.train()
    for epoch in range(cfg["training"]["epochs"]):
        losses = []
        for X, y in dl:
            opt.zero_grad(); pred = model(X); loss = loss_fn(pred, y); loss.backward(); opt.step()
            losses.append(loss.item())
        print(f"epoch {epoch+1}: loss={np.mean(losses):.4f}")

    os.makedirs(cfg["artifacts_dir"], exist_ok=True)
    torch.save(model.state_dict(), os.path.join(cfg["artifacts_dir"], "model.pt"))
    save_artifacts(cfg, {"final_loss": float(np.mean(losses))}, out_dir=cfg["artifacts_dir"])

if __name__ == "__main__":
    main()
