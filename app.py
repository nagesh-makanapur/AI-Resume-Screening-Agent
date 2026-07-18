from parser.extractor import ResumeExtractor
from parser.information_extractor import InformationExtractor
from utils.skill_loader import load_skills

text = ResumeExtractor.extract("resumes/Nagesh.pdf")

skills_db = load_skills("assets/skills.txt")

name = InformationExtractor.extract_name(text)
email = InformationExtractor.extract_email(text)
phone = InformationExtractor.extract_phone(text)
skills = InformationExtractor.extract_skills(text, skills_db)
education = InformationExtractor.extract_education(text)
print("="*50)
print("Name :", name)
print("Email :", email)
print("Phone :", phone)

print("\nSkills Found")

for skill in skills:
    print("-", skill)

print("\nEducation")

for degree in education:
    print("-", degree)