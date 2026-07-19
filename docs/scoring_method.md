# Resume Scoring Method

## Overview

The AI Resume Screening Agent evaluates candidates using a weighted scoring approach. Each resume is compared against the Job Description (JD), and scores are assigned based on multiple evaluation criteria.

## Scoring Criteria

| Criteria | Weight |
|----------|--------|
| Skill Matching | 50% |
| Semantic Similarity | 20% |
| Education Match | 20% |
| Experience Match | 10% |

## Score Calculation

Final Score = (Skill Score × 0.50) +
              (Semantic Similarity × 0.20) +
              (Education Score × 0.20) +
              (Experience Score × 0.10)

## Why This Approach?

- Skill Matching has the highest weight because technical skills are the primary hiring requirement.
- Semantic Similarity measures how closely the resume aligns with the overall job description.
- Education Match verifies whether the candidate satisfies the required educational qualifications.
- Experience Match rewards candidates whose experience aligns with the job requirements.

This weighted approach provides a balanced and transparent evaluation of each candidate.