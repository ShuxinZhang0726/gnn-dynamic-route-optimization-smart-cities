from pathlib import Path

def test_repo_structure():
    assert Path('configs/train_gat.yaml').exists()
    assert Path('scripts/train.py').exists()
    assert Path('src/gnnroute/models.py').exists()
