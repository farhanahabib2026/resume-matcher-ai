import json
import random
from pathlib import Path

SEED = 42
BASE = Path(__file__).resolve().parents[2]
DATA_DIR = BASE / "data"

SKILLS = ["Python", "SQL", "JavaScript", "HTML", "CSS", "Java", "AWS", "Excel", "Communication", "Project Management"]
CITIES = ["Karachi", "Lahore", "Islamabad", "Peshawar", "Quetta", "Hyderabad"]
TITLES = ["Data Analyst", "Web Developer", "Python Developer", "HR Assistant", "Marketing Associate", "Accountant"]

def main():
    random.seed(SEED)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # 300 Candidates
    candidates = []
    for i in range(1, 301):
        skills = random.sample(SKILLS, random.randint(3, 6))
        candidates.append({
            "candidate_id": f"C{i:03d}",
            "name": f"Candidate {i}",
            "skills": skills,
            "experience_years": random.randint(0, 8),
            "city": random.choice(CITIES),
            "education": random.choice(["Bachelors", "Masters", "Intermediate"])
        })
    with open(DATA_DIR / "candidates.jsonl", "w", encoding="utf-8") as f:
        for c in candidates:
            f.write(json.dumps(c) + "\n")

    # 60 Jobs
    jobs = []
    for j in range(1, 61):
        jobs.append({
            "job_id": f"J{j:03d}",
            "title": random.choice(TITLES),
            "required_skills": random.sample(SKILLS, random.randint(3, 5)),
            "city": random.choice(CITIES),
            "min_experience": random.randint(0, 3)
        })
    with open(DATA_DIR / "jobs.jsonl", "w", encoding="utf-8") as f:
        for job in jobs:
            f.write(json.dumps(job) + "\n")

    # 1200 Outcomes
    outcomes = []
    for k in range(1200):
        outcomes.append({
            "candidate_id": f"C{random.randint(1, 300):03d}",
            "job_id": f"J{random.randint(1, 60):03d}",
            "outcome": random.choice(["applied", "shortlisted", "rejected"])
        })
    with open(DATA_DIR / "outcomes.jsonl", "w", encoding="utf-8") as f:
        for o in outcomes:
            f.write(json.dumps(o) + "\n")

    print("Done: 300 candidates, 60 jobs, 1200 outcomes with seed=42")

if __name__ == "__main__":
    main()
