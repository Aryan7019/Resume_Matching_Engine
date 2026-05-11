import math

SKILL_ALIASES = {
"python":"python","pyhton":"python","java":"java","javascript":"javascript",
"javascrpit":"javascript","js":"javascript","typescript":"typescript",
"typescrpit":"typescript","c++":"cpp","cpp":"cpp","r":"r","kotlin":"kotlin",
"machinelearning":"machine_learning","machine learning":"machine_learning",
"ml":"machine_learning","sklearn":"machine_learning",
"deeplearning":"deep_learning","deep learning":"deep_learning",
"deep-learning":"deep_learning","tensorflow":"tensorflow","pytorch":"pytorch",
"keras":"keras","nlp":"nlp","bert":"bert","xgboost":"xgboost",
"feature engineering":"feature_engineering","statistics":"statistics",
"stats":"statistics","regression":"regression","clustering":"clustering",
"data-viz":"data_visualization","data visualization":"data_visualization",
"data viz":"data_visualization","matplotlib":"data_visualization",
"tableau":"data_visualization","power-bi":"data_visualization",
"power bi":"data_visualization","powerbi":"data_visualization",
"pandas":"pandas","numpy":"numpy","react":"react","reacts":"react",
"reactjs":"react","vue":"vue","vue.js":"vue","vuejs":"vue","redux":"redux",
"tailwind":"tailwind","html/css":"html_css","html css":"html_css",
"html":"html_css","css":"html_css","jest":"jest","graphql":"graphql",
"node.js":"nodejs","nodejs":"nodejs","node js":"nodejs","flask":"flask",
"spring boot":"spring_boot","springboot":"spring_boot","rest api":"rest_api",
"rest":"rest_api","restapi":"rest_api","microservices":"microservices",
"sql":"sql","mysql":"mysql","mysq":"mysql","postgresql":"postgresql",
"postgres":"postgresql","mongodb":"mongodb","redis":"redis","docker":"docker",
"kubernetes":"kubernetes","kubernates":"kubernetes","k8s":"kubernetes",
"ci/cd":"ci_cd","cicd":"ci_cd","ci cd":"ci_cd","aws":"aws",
"android":"android","firebase":"firebase","algorithms":"algorithms",
"algoritms":"algorithms","data structure":"data_structures",
"data structures":"data_structures",
"competitive programming":"competitive_programming","ui/ux":"ui_ux",
"ui ux":"ui_ux","figma":"figma"
}

def normalize_skills(raw_string):
    tokens = [t.strip().lower() for t in raw_string.split(',')]
    sorted_keys = sorted(SKILL_ALIASES.keys(), key=len, reverse=True)
    result = []
    seen = set()
    for token in tokens:
        for key in sorted_keys:
            if token == key:
                canonical = SKILL_ALIASES[key]
                if canonical not in seen:
                    result.append(canonical)
                    seen.add(canonical)
                break
    return result

resumes = [
    ("Arjun Sharma",    "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"),
    ("Priya Nair",      "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"),
    ("Rahul Gupta",     "Java, Spring Boot, MySql, Microservices, Docker, kubernates"),
    ("Sneha Patel",     "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"),
    ("Vikram Singh",    "C++, Algoritms, Data Structure, competitive programming, python"),
    ("Ananya Krishnan", "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"),
    ("Karan Mehta",     "Python, Sklearn, XGboost, feature engineering, SQL, tableau"),
    ("Deepika Rao",     "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"),
    ("Aditya Kumar",    "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"),
    ("Meera Iyer",      "python, R, statistics, ML, regression, clustering, Power-BI")
]

# Step 1: Normalize
normalized_resumes = [(name, normalize_skills(skills)) for name, skills in resumes]

# Step 2: Build vocabulary
vocabulary = sorted(set(skill for _, skills in normalized_resumes for skill in skills))

# Step 3: Document frequency
df = {skill: sum(1 for _, skills in normalized_resumes if skill in skills) for skill in vocabulary}

# Step 4: TF-IDF vectors
tfidf_vectors = []
for _, skills in normalized_resumes:
    n = len(skills)
    vec = []
    for skill in vocabulary:
        if skill in skills:
            tf = 1 / n
            idf = math.log(10 / df[skill])
            vec.append(tf * idf)
        else:
            vec.append(0.0)
    tfidf_vectors.append(vec)

# Step 5: JD binary vectors
jd_raw = [
    "Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, Data Visualization, NLP, BERT, Feature Engineering, Statistics",
    "Java, Spring Boot, MySQL, PostgreSQL, Microservices, Docker, Kubernetes, REST API, CI/CD, Redis",
    "JavaScript, React, Vue, TypeScript, REST API, HTML/CSS, Node.js, GraphQL, Redux, Jest, AWS"
]
jd_skills = [normalize_skills(j) for j in jd_raw]
jd_vectors = [[1 if skill in jd else 0 for skill in vocabulary] for jd in jd_skills]

# Step 6: Cosine similarity
def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x ** 2 for x in a))
    norm_b = math.sqrt(sum(x ** 2 for x in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)

jd_labels = [
    "JD-1 — Kakao (ML Engineer)",
    "JD-2 — Naver (Backend Engineer)",
    "JD-3 — Line (Frontend Engineer)"
]

for j, (jd_vec, label) in enumerate(zip(jd_vectors, jd_labels)):
    scores = []
    for i, (name, _) in enumerate(normalized_resumes):
        score = cosine(tfidf_vectors[i], jd_vec)
        scores.append((name, score))
    scores.sort(key=lambda x: (-x[1], x[0]))
    top3 = scores[:3]
    print(label)
    print(", ".join(f"{name}({round(score, 2)})" for name, score in top3))
