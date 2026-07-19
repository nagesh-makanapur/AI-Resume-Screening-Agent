import re
import spacy

nlp = spacy.load("en_core_web_sm")

class InformationExtractor:

    @staticmethod
    def extract_email(text):

        pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

        match = re.search(pattern, text)

        if match:
            return match.group()

        return None

    @staticmethod
    def extract_phone(text):

        pattern = r'(\+91[\-\s]?)?[6-9]\d{9}'

        match = re.search(pattern, text)

        if match:
            return match.group()

        return None
    
    @staticmethod
    def extract_name(text):

        lines = text.split("\n")

        # Check the first 10 lines of the resume
        for line in lines[:10]:
            line = line.strip()

            if (
                len(line) > 2
                and len(line.split()) <= 4
                and "resume" not in line.lower()
                and "curriculum" not in line.lower()
                and "email" not in line.lower()
                and "phone" not in line.lower()
                and "github" not in line.lower()
                and "linkedin" not in line.lower()
            ):
                return line

        # Fallback to spaCy
        doc = nlp(text)

        for entity in doc.ents:
            if entity.label_ == "PERSON":
                return entity.text

        return "Not Found"
    
    @staticmethod
    def extract_skills(text, skills_database):

        import re

        found_skills = []

        resume_text = text.lower()

        # Normalize common variations
        resume_text = resume_text.replace("react.js", "react")
        resume_text = resume_text.replace("node.js", "node")
        resume_text = resume_text.replace("express.js", "express")
        resume_text = resume_text.replace("html5", "html")
        resume_text = resume_text.replace("css3", "css")
        resume_text = resume_text.replace("restful apis", "rest api")
        resume_text = resume_text.replace("restful api", "rest api")
        resume_text = resume_text.replace("rest apis", "rest api")

        for skill in skills_database:

            pattern = r"\b" + re.escape(skill.lower()) + r"\b"

            if re.search(pattern, resume_text):
                found_skills.append(skill)

        return sorted(list(set(found_skills)))

    

    @staticmethod
    def extract_education(text):

        education_keywords = [
            "Bachelor of Engineering",
            "Bachelor of Technology",
            "B.E",
            "B.Tech",
            "M.E",
            "M.Tech",
            "MCA",
            "BCA",
            "MBA",
            "B.Sc",
            "M.Sc",
            "Diploma",
            "Computer Science",
            "Information Technology",
            "Electronics",
            "Electrical",
            "Mechanical",
            "Civil"
        ]

        found = []

        lower_text = text.lower()

        for keyword in education_keywords:

            if keyword.lower() in lower_text:
                found.append(keyword)

        return sorted(list(set(found)))
    

    @staticmethod
    def extract_experience(text):

        # Look for patterns like:
        # 2 years, 2+ years, 3 yrs, 1.5 years

        pattern = r'(\d+(\.\d+)?\+?\s*(years?|yrs?))'

        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            return match.group(1)

        # If no experience is found, assume fresher
        if "fresher" in text.lower():
            return "Fresher"

        return "Not Mentioned"
    

    @staticmethod
    def calculate_skill_match(resume_skills, jd_skills):

        if not jd_skills:
            return 0

        matched = set(resume_skills).intersection(set(jd_skills))

        return round(len(matched) / len(jd_skills) * 100, 2)
