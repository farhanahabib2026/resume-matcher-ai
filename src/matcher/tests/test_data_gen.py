import json
from pathlib import Path
import sys
sys.path.insert(0, "src")
from matcher.data_gen import main

def test_seed_42_is_deterministic(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    main()
    first = (tmp_path / "data" / "candidates.jsonl").read_text()
    main()
    second = (tmp_path / "data" / "candidates.jsonl").read_text()
    assert first == second

def test_counts(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    main()
    assert len((tmp_path / "data" / "candidates.jsonl").read_text().strip().splitlines()) == 300
    assert len((tmp_path / "data" / "jobs.jsonl").read_text().strip().splitlines()) == 60
    assert len((tmp_path / "data" / "outcomes.jsonl").read_text().strip().splitlines()) == 1200
