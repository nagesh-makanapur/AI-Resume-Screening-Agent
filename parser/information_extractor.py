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

        doc = nlp(text)

        for entity in doc.ents:

            if entity.label_ == "PERSON":
                return entity.text

        return "Not Found"
    
    @staticmethod
    def extract_skills(text, skills_database):

        found_skills = []

        resume_text = text.lower()

        for skill in skills_database:

            if skill.lower() in resume_text:
                found_skills.append(skill)

        return sorted(list(set(found_skills)))