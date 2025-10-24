import torch, torch.nn as nn

def build_model(name: str, input_dim: int, hidden_dim: int):
    name = name.lower()
    if name == "gat":
        return SimpleMLP(input_dim, hidden_dim)  # placeholder; integrate torch-geometric if desired
    elif name == "gcn":
        return SimpleMLP(input_dim, hidden_dim)
    elif name == "dcrnn":
        return SimpleMLP(input_dim, hidden_dim)
    else:
        raise ValueError(f"Unknown model {name}")

class SimpleMLP(nn.Module):
    def __init__(self, input_dim, hidden_dim):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, 1)
        )
    def forward(self, x):
        return self.net(x)
