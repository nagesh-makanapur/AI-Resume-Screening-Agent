def load_skills(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        skills = [line.strip() for line in file if line.strip()]

    return skills