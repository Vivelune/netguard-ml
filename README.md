# NetGuard-ML

Machine learning-based network intrusion detection: a reproducible training pipeline,
a PyTorch model compared against gradient boosting, and a FastAPI inference service.

> **Status:** 🚧 Under active development. See the roadmap below.

## Goals

- Train and compare classical ML and neural network models for detecting malicious network traffic
- Evaluate honestly: report false positive rate and test generalization to unseen attack types
- Serve the final model through a documented, containerized REST API

## Roadmap

- [x] Phase 0: Project setup
- [x] Phase 1: Data acquisition and loading
- [ ] Phase 2: Exploratory data analysis
- [ ] Phase 3: Preprocessing pipeline
- [ ] Phase 4: Baseline models and experiment tracking
- [ ] Phase 5: Class imbalance and hyperparameter tuning
- [ ] Phase 6: PyTorch neural network
- [ ] Phase 7: Final evaluation and explainability
- [ ] Phase 8: FastAPI inference service
- [ ] Phase 9: Docker and CI

## Development setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pre-commit install
pytest
