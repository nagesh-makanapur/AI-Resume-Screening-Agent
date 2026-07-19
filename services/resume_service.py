import os

from parser.extractor import ResumeExtractor
from parser.information_extractor import InformationExtractor
from parser.jd_parser import JDParser

from utils.skill_loader import load_skills

from nlp.similarity import SimilarityEngine
from nlp.matcher import SkillMatcher
from nlp.scoring import ScoringEngine


class ResumeService:

    @staticmethod
    def process_all_resumes(resume_folder, jd_file):

        skills_db = load_skills("assets/skills.txt")

        jd_text = JDParser.read(jd_file)

        jd_skills = InformationExtractor.extract_skills(
            jd_text,
            skills_db
        )

        results = []

        for file in os.listdir(resume_folder):

            if not file.endswith(".pdf"):
                continue

            resume_path = os.path.join(
                resume_folder,
                file
            )

            text = ResumeExtractor.extract(resume_path)

            name = InformationExtractor.extract_name(text)
            email = InformationExtractor.extract_email(text)
            phone = InformationExtractor.extract_phone(text)

            skills = InformationExtractor.extract_skills(
                text,
                skills_db
            )

            education = InformationExtractor.extract_education(text)

            experience = InformationExtractor.extract_experience(text)

            semantic_score = SimilarityEngine.calculate_similarity(
                text,
                jd_text
            )

            skill_result = SkillMatcher.match(
                skills,
                jd_skills
            )

            education_score = 100 if education else 0

            if experience == "Not Mentioned":
                experience_score = 50
            else:
                experience_score = 100

            final_score = ScoringEngine.calculate_score(
                skill_score=skill_result["score"],
                education_score=education_score,
                experience_score=experience_score,
                semantic_score=semantic_score
            )

            results.append({

                "name": name,

                "email": email,

                "phone": phone,

                "skills": skills,

                "education": education,

                "experience": experience,

                "semantic_score": semantic_score,

                "skill_score": skill_result["score"],

                "matched_skills": skill_result["matched"],

                "missing_skills": skill_result["missing"],

                "final_score": final_score
            })

        return results