import spacy

nlp = spacy.load("en_core_web_sm")

def evaluate_answer(answer, expected_keywords):
    answer_doc = nlp(answer.lower())

    score = 0
    feedback_keywords = []

    for keyword in expected_keywords:
        if keyword.lower() in answer.lower():
            score += 1
            feedback_keywords.append(keyword)

    # FIXED clarity score
    clarity = len(list(answer_doc.sents))

    return score, feedback_keywords, clarity
