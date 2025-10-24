# Model Card: Dynamic Route GNN

- **Intended Use**: Estimating time-varying edge costs and computing routes in urban networks.
- **Factors**: Time-of-day, incidents, weather (optional), holidays.
- **Metrics**: Edge-level MAE/RMSE; O/D route error; robustness under incident scenarios.
- **Ethics**: Avoid disparate impact: report zone-level fairness metrics.
- **Limitations**: Sparse sensors; covariate shift; requires retraining for new cities.
