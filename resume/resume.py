def loaddata(resumefile, jd_file):
    resumes = []
    with open(resume_file, 'r') as f:
        for line in f:
            resumeid, rawskills = line.strip().split(',')
            resumes.append({
                'Resume ID': resume_id,
                'Raw Skills': raw_skills
            })

    jds = []
    with open(jd_file, 'r') as f:
        for line in f:
            jdid, requiredskills, preferred_skills = line.strip().split(',')
            jds.append({
                'JD ID': jd_id,
                'Required Skills': required_skills,
                'Preferred Skills': preferred_skills
            })

    return resumes, jds

def preprocess_data(resumes, jds):
    for resume in resumes:
        resume['Raw Skills'] = resume['Raw Skills'].lower()
    for jd in jds:
        jd['Required Skills'] = jd['Required Skills'].lower()
        jd['Preferred Skills'] = jd['Preferred Skills'].lower()
    return resumes, jds

def normalize_skills(resumes, jds):
    skill_aliases = {
        'python': 'python',
        'java': 'java',
        'javascript': 'javascript',
        # Add more aliases as needed
    }

    for resume in resumes:
        normalized_skills = []
        for skill in resume['Raw Skills'].split():
            for alias, normalizedskill in skillaliases.items():
                if alias in skill:
                    normalizedskills.append(normalizedskill)
                    break
            else:
                normalized_skills.append(skill)
        resume['Normalized Skills'] = ' '.join(normalized_skills)

    for jd in jds:
        normalizedrequiredskills = []
        for skill in jd['Required Skills'].split():
            for alias, normalizedskill in skillaliases.items():
                if alias in skill:
                    normalizedrequiredskills.append(normalized_skill)
                    break
            else:
                normalizedrequiredskills.append(skill)
        jd['Normalized Required Skills'] = ' '.join(normalizedrequiredskills)

        normalizedpreferredskills = []
        for skill in jd['Preferred Skills'].split():
            for alias, normalizedskill in skillaliases.items():
                if alias in skill:
                    normalizedpreferredskills.append(normalized_skill)
                    break
            else:
                normalizedpreferredskills.append(skill)
        jd['Normalized Preferred Skills'] = ' '.join(normalizedpreferredskills)

    return resumes, jds

def calculatetfidf(resumes, jds):
    tf_idf = {}
    for resume in resumes:
        skills = resume['Normalized Skills'].split()
        for skill in set(skills):
            tf_idf[(resume['Resume ID'], skill)] = skills.count(skill) / len(skills)

    jdtfidf = {}
    for jd in jds:
        required_skills = jd['Normalized Required Skills'].split()
        for skill in set(required_skills):
            jdtfidf[(jd['JD ID'], skill)] = requiredskills.count(skill) / len(requiredskills)

    return tfidf, jdtf_idf

def rankresumes(tfidf, jdtfidf, resumes, jds):
    rankings = []
    for jd in jds:
        jd_id = jd['JD ID']
        required_skills = jd['Normalized Required Skills'].split()
        similarities = []
        for resume in resumes:
            resume_id = resume['Resume ID']
            skills = resume['Normalized Skills'].split()
            similarity = 0
            for skill in required_skills:
                if (resumeid, skill) in tfidf:
                    similarity += tfidf[(resumeid, skill)]
            similarities.append((resume_id, similarity))

        similarities.sort(key=lambda x: x[1], reverse=True)
        top_3 = similarities[:3]

        rankings.append({
            'JD ID': jd_id,
            'Top 3 Resumes': top_3
        })

    return rankings

def print_results(rankings):
    for ranking in rankings:
        print(f"JD ID: {ranking['JD ID']}")
        print("Top 3 Resumes:")
        for resume in ranking['Top 3 Resumes']:
            print(f"Resume ID: {resume[0]}, Similarity: {resume[1]}")
        print()

def main(resumefile, jdfile):
    resumes, jds = loaddata(resumefile, jd_file)
    resumes, jds = preprocess_data(resumes, jds)
    resumes, jds = normalize_skills(resumes, jds)
    tfidf, jdtfidf = calculatetf_idf(resumes, jds)
    rankings = rankresumes(tfidf, jdtfidf, resumes, jds)
    print_results(rankings)

if name == "main":
    main('resumes.txt', 'jds.txt')