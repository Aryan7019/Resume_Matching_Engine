# Resume Matching Engine
> Redrob AI Campus Hackathon — Individual Competition  
> Powered by McKinley Rice

---

## Overview

A Python program that matches student resumes against job descriptions using **TF-IDF vectors** and **cosine similarity** — built from scratch with zero external libraries.

Given 10 noisy resumes from Indian university students and 3 JDs from Korean tech companies (Kakao, Naver, Line), the engine normalizes messy skill data, computes similarity scores, and ranks the top 3 candidates per job role.

---

## Features

- Skill normalization — handles typos, inconsistent casing, multi-word phrases
- Alias mapping — 80+ raw skill variants mapped to canonical names
- TF-IDF vector computation — from scratch using only `math`
- Binary JD vectors — built over shared vocabulary
- Cosine similarity ranking — top 3 candidates per JD with tie-breaking

---

## Project Structure

```
resume-matching-engine/
│
├── resume_matcher.py   # Main program — run this
└── README.md           # You are here
```

---

## How It Works

### Step 1 — Skill Normalization
Each resume's raw skill string is split by comma, lowercased, and matched against `SKILL_ALIASES`. Multi-word phrases like `"spring boot"` or `"deep learning"` are matched before single tokens. Unrecognized tokens are discarded.

```
Raw Input  →  "Pyhton, Deep-learning, pandas, matplotlib"
Normalized →  ['python', 'deep_learning', 'pandas', 'data_visualization']
```

### Step 2 — Vocabulary Construction
A shared vocabulary is built from all normalized, deduplicated skills across all 10 resumes, sorted alphabetically. This ensures consistent vector alignment.

### Step 3 — TF-IDF Vectors (Resumes only)
```
TF  = 1 / N          where N = total unique skills in resume
IDF = ln(10 / df)    where df = number of resumes containing that skill
TF-IDF = TF × IDF
```

### Step 4 — Binary JD Vectors
For each JD, skills are normalized using the same pipeline and mapped to a binary vector over the shared vocabulary (1 = skill present, 0 = not present).

### Step 5 — Cosine Similarity & Ranking
```
Cosine(A, B) = (A · B) / (|A| × |B|)
```
All 10 candidates are ranked per JD. Ties broken alphabetically by name.

---

## Requirements

- Python 3.x
- No external libraries — only `math` from standard library

---

## Usage

```bash
# Clone or download the file, then run:
python resume_matcher.py
```

---

## Output Format

```
JD-1 — Kakao (ML Engineer)
Name(score), Name(score), Name(score)

JD-2 — Naver (Backend Engineer)
Name(score), Name(score), Name(score)

JD-3 — Line (Frontend Engineer)
Name(score), Name(score), Name(score)
```

Scores are rounded to 2 decimal places.

---

## Dataset

### Resumes — 10 Candidates

| ID | Candidate | Background |
|----|-----------|------------|
| 01 | Arjun Sharma | TCS Intern · BITS Pilani CSE 2024 |
| 02 | Priya Nair | Freelance Web Developer · VIT IT 2024 |
| 03 | Rahul Gupta | Infosys SDE Intern · IIT Delhi 2023 |
| 04 | Sneha Patel | IISc Research Assistant · IIIT Hyderabad AI 2024 |
| 05 | Vikram Singh | Google SWE Intern · IIT Bombay 2024 |
| 06 | Ananya Krishnan | Full Stack Developer · NIT Trichy 2022 |
| 07 | Karan Mehta | Data Analyst · Delhi University 2023 |
| 08 | Deepika Rao | Samsung Android Intern · NSIT 2024 |
| 09 | Aditya Kumar | Frontend SDE · Flipkart / IIIT Bangalore |
| 10 | Meera Iyer | Data Science Intern · Wipro 2024 |

### Job Descriptions — 3 Roles

| JD | Company | Role |
|----|---------|------|
| JD-1 | Kakao (Seoul) | ML Engineer |
| JD-2 | Naver (Seongnam) | Backend Engineer |
| JD-3 | Line (Seoul) | Frontend Engineer |

---

## Implementation Rules

- No external libraries (numpy, pandas, scikit-learn etc. are prohibited)
- `SKILL_ALIASES` must not be modified
- Multi-word phrases matched before single tokens
- IDF uses natural logarithm, no smoothing
- TF computed post-deduplication (always 1/N)

---

## Built With

- Python 3
- Redrob AI (coding assistant)
- `math` — standard library only

---

*Redrob AI Campus Hackathon · Powered by McKinley Rice*
