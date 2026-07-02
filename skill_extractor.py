import pandas as pd

class SkillExtractor:

    def __init__(self):

        df = pd.read_csv("data/skills.csv")

        print("Columns:", df.columns.tolist())

        self.skills = df.iloc[:, 0].astype(str).dropna().tolist()

    def extract_skills(self, text):

        found = []

        for skill in self.skills:
            if skill.lower() in text.lower():
                found.append(skill)

        return found