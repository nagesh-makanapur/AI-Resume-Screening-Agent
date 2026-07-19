from parser.extractor import ResumeExtractor
from parser.information_extractor import InformationExtractor
from utils.skill_loader import load_skills
from parser.jd_parser import JDParser
from nlp.similarity import SimilarityEngine
from nlp.matcher import SkillMatcher
from nlp.scoring import ScoringEngine

# -------------------------------
# Load Resume
# -------------------------------

text = ResumeExtractor.extract("resumes/Nagesh.pdf")

# Load Skills Database
skills_db = load_skills("assets/skills.txt")

# Extract Resume Information
name = InformationExtractor.extract_name(text)
email = InformationExtractor.extract_email(text)
phone = InformationExtractor.extract_phone(text)
skills = InformationExtractor.extract_skills(text, skills_db)
education = InformationExtractor.extract_education(text)
experience = InformationExtractor.extract_experience(text)

# -------------------------------
# Print Resume Details
# -------------------------------

print("=" * 60)
print("RESUME DETAILS")
print("=" * 60)

print("Name :", name)
print("Email :", email)
print("Phone :", phone)

print("\nSkills Found")
for skill in skills:
    print("-", skill)

print("\nEducation")
for degree in education:
    print("-", degree)

print("\nExperience")
print(experience)

# -------------------------------
# Read Job Description
# -------------------------------

jd_text = JDParser.read("jd/sample_jd.txt")

jd_skills = InformationExtractor.extract_skills(
    jd_text,
    skills_db
)

# -------------------------------
# Semantic Similarity
# -------------------------------

semantic_score = SimilarityEngine.calculate_similarity(
    text,
    jd_text
)

print("\nSemantic Similarity :", semantic_score, "%")

# -------------------------------
# Skill Matching
# -------------------------------

skill_result = SkillMatcher.match(
    skills,
    jd_skills
)

print("\n" + "=" * 60)
print("SKILL MATCH")
print("=" * 60)

print("Skill Score :", skill_result["score"], "%")

print("\nMatched Skills")

for skill in skill_result["matched"]:
    print("✓", skill)

print("\nMissing Skills")

for skill in skill_result["missing"]:
    print("✗", skill)

# -------------------------------
# Education Score
# -------------------------------

education_score = 100 if education else 0

# -------------------------------
# Experience Score
# -------------------------------

if experience == "Not Mentioned":
    experience_score = 50
else:
    experience_score = 100

# -------------------------------
# Final Weighted Score
# -------------------------------

final_score = ScoringEngine.calculate_score(
    skill_score=skill_result["score"],
    education_score=education_score,
    experience_score=experience_score,
    semantic_score=semantic_score
)

print("\n" + "=" * 60)
print("FINAL RESULT")
print("=" * 60)

print("Semantic Score  :", semantic_score, "%")
print("Skill Score     :", skill_result["score"], "%")
print("Education Score :", education_score, "%")
print("Experience Score:", experience_score, "%")

print("\nFinal Resume Score :", final_score, "%")