# gnn-dynamic-route-optimization-smart-cities

**Graph Neural Networks for Dynamic Route Optimization in Smart Cities**

A production-grade, research-friendly repository for building, training, and evaluating
graph neural network (GNN) models that compute **dynamic, congestion-aware routes** on large, time-varying urban road networks.
Includes data schemas, configs, Docker, CI, tests, experiment tracking, and documentation.

> TL;DR: Ingest traffic streams → construct spatiotemporal graphs → learn edge travel-time distributions → optimize routes via learned costs → evaluate latency, robustness, and fairness across city zones.

## Key Features
- **Modular pipeline**: `ingest → preprocess → graph-build → train → evaluate → route`
- **GNN models**: GCN, GAT, GraphSAGE, and Temporal GNN baselines (DCRNN-style)
- **Multi-objective routing**: latency, reliability, emissions proxy, fairness constraints
- **Experiment tracking**: MLflow-ready, deterministic seeds, config-driven runs (Hydra-esque)
- **Reproducibility**: pinned deps, Dockerfile, environment.yml, seeds, artifact manifests
- **CI/CD**: lint, type-check, tests, and docs build on every PR

## Quickstart
```bash
# Option A: Python
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
pre-commit install

# Option B: Conda
conda env create -f environment.yml
conda activate gnn-route

# Smoke test
make test
```

## Minimal Example
```bash
# 1) Generate toy data and graph
python scripts/generate_toy_data.py --out data/raw/toy --n_nodes 200 --n_edges 1200

# 2) Preprocess & build graph
python scripts/build_graph.py --in data/raw/toy --out data/processed/toy_graph.pq

# 3) Train
python scripts/train.py config/train_gat.yaml

# 4) Evaluate & route between O/D pairs
python scripts/evaluate.py --graph data/processed/toy_graph.pq --model runs/latest/model.pt
python scripts/route.py --graph data/processed/toy_graph.pq --model runs/latest/model.pt --od examples/od_pairs/toy_od.csv
```

## Project Layout
```
.
├── src/gnnroute/...
├── configs/
├── scripts/
├── notebooks/
├── docs/
├── tests/
└── .github/workflows/
```

## Citation
If you use this repository, please cite using `CITATION.cff` or the BibTeX in `docs/references.bib`.
