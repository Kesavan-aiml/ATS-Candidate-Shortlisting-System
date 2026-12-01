# ATS INTERVIEW CANDIDATE SHORTLISTING SYSTEM
required_skills = {"python", "java"}

bonus_skills = {"sql", "machine learning", "html"}

MIN_EXP = 1
MIN_CGPA = 6.0

def skill_score(skills):

    required = required_skills.intersection(skills)
    bonus = bonus_skills.intersection(skills)

    if required != required_skills:
        return 0

    score = 45 + (len(bonus) / len(bonus_skills)) * 15

    return score

def experience_score(exp):

    return min(exp / 3, 1) * 25

def cgpa_score(cgpa):

    return (cgpa / 10) * 15

def evaluate(candidate):

    if candidate["experience"] < MIN_EXP:
        return False

    if candidate["cgpa"] < MIN_CGPA:
        return False

    skills = candidate["skills"]

    if not required_skills.issubset(skills):
        return False

    s = skill_score(skills)
    e = experience_score(candidate["experience"])
    c = cgpa_score(candidate["cgpa"])

    candidate["ats_score"] = round(s + e + c, 2)

    return True

candidates = []

n = int(input("Enter number of candidates: "))

for i in range(n):

    print("\nCandidate", i + 1)

    name = input("Enter name: ")

    cgpa = float(input("Enter CGPA: "))

    exp = float(input("Enter experience in years: "))

    skills = input("Enter skills separated by commas: ").lower()

    skills = {x.strip() for x in skills.split(",")}

    candidate = {
        "name": name,
        "cgpa": cgpa,
        "experience": exp,
        "skills": skills
    }

    candidates.append(candidate)

eligible = []

for candidate in candidates:

    if evaluate(candidate):
        eligible.append(candidate)

eligible.sort(
    key=lambda x: x["ats_score"],
    reverse=True
)


k = int(input("\nEnter Top K candidates: "))

shortlist = eligible[:k]


print("\n====== ATS SHORTLIST ======")

if not shortlist:
    print("No eligible candidates found.")

for candidate in shortlist:

    print("\nName:", candidate["name"])
    print("CGPA:", candidate["cgpa"])
    print("Experience:", candidate["experience"])
    print("ATS Score:", candidate["ats_score"], "/ 100")

print("\nEligible Candidates:", len(eligible))
print("Shortlisted Candidates:", len(shortlist))