from pathlib import Path

import numpy as np
import pandas as pd


RNG = np.random.default_rng(42)
OUTPUT = Path(__file__).resolve().parent.parent / "dataset" / "career_dataset.csv"
DOMAINS = {
    "Artificial Intelligence": {
        "CGPA": 8.2, "Math_Strength": 9, "Python": 9, "DSA": 8, "Machine_Learning": 9,
        "SQL": 6, "Web_Development": 4, "Communication": 7, "Leadership": 6, "Teamwork": 7,
        "Presentation": 6, "Problem_Solving": 9, "Projects": 5, "Certifications": 3,
        "Hackathons": 3, "Internship_Months": 4,
    },
    "Data Science": {
        "CGPA": 8.0, "Math_Strength": 8, "Python": 8, "DSA": 6, "Machine_Learning": 8,
        "SQL": 8, "Web_Development": 4, "Communication": 7, "Leadership": 6, "Teamwork": 7,
        "Presentation": 8, "Problem_Solving": 8, "Projects": 4, "Certifications": 3,
        "Hackathons": 2, "Internship_Months": 4,
    },
    "Web Development": {
        "CGPA": 7.4, "Math_Strength": 6, "Python": 6, "DSA": 7, "Machine_Learning": 4,
        "SQL": 7, "Web_Development": 9, "Communication": 7, "Leadership": 6, "Teamwork": 8,
        "Presentation": 6, "Problem_Solving": 8, "Projects": 6, "Certifications": 2,
        "Hackathons": 3, "Internship_Months": 5,
    },
    "Cyber Security": {
        "CGPA": 7.7, "Math_Strength": 7, "Python": 7, "DSA": 8, "Machine_Learning": 4,
        "SQL": 6, "Web_Development": 6, "Communication": 6, "Leadership": 6, "Teamwork": 7,
        "Presentation": 5, "Problem_Solving": 9, "Projects": 4, "Certifications": 4,
        "Hackathons": 3, "Internship_Months": 4,
    },
    "Cloud Computing": {
        "CGPA": 7.5, "Math_Strength": 6, "Python": 7, "DSA": 6, "Machine_Learning": 4,
        "SQL": 7, "Web_Development": 7, "Communication": 7, "Leadership": 7, "Teamwork": 8,
        "Presentation": 6, "Problem_Solving": 8, "Projects": 5, "Certifications": 4,
        "Hackathons": 2, "Internship_Months": 5,
    },
}


def clipped(value, low=1, high=10):
    return int(np.clip(round(value), low, high))


def create_record(domain, profile):
    record = {}
    for key, mean in profile.items():
        if key == "CGPA":
            record[key] = round(float(np.clip(RNG.normal(mean, 0.75), 5.0, 10.0)), 2)
        elif key in {"Projects", "Certifications", "Hackathons"}:
            record[key] = max(0, int(round(RNG.normal(mean, 1.5))))
        elif key == "Internship_Months":
            record[key] = max(0, int(round(RNG.normal(mean, 2.5))))
        else:
            record[key] = clipped(RNG.normal(mean, 1.25))
    record["Interest"] = domain if RNG.random() < 0.78 else RNG.choice(list(DOMAINS))
    record["Career_Domain"] = domain
    return record


def main():
    records = []
    for domain, profile in DOMAINS.items():
        records.extend(create_record(domain, profile) for _ in range(300))
    dataframe = pd.DataFrame(records).sample(frac=1, random_state=42).reset_index(drop=True)
    OUTPUT.parent.mkdir(exist_ok=True)
    dataframe.to_csv(OUTPUT, index=False)
    print(f"Generated {len(dataframe)} realistic records at {OUTPUT}")
    print(dataframe["Career_Domain"].value_counts().to_string())


if __name__ == "__main__":
    main()
