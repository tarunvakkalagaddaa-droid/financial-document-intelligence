"""Find the passages most relevant to a question, using TF-IDF."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def chunk(text: str, size: int = 3) -> list:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return ["\n".join(lines[i:i + size]) for i in range(0, len(lines), size)]


def search(text: str, question: str, top_k: int = 3) -> list:
    """Return [(passage, score)], best first. Matches words, not meaning."""
    passages = chunk(text)
    if not passages or not question.strip():
        return []
    vectorizer = TfidfVectorizer()  # keep words like "amount", "due"
    try:
        matrix = vectorizer.fit_transform(passages)
    except ValueError:  # no usable words
        return []
    scores = cosine_similarity(vectorizer.transform([question]), matrix)[0]
    ranked = sorted(zip(passages, scores), key=lambda p: p[1], reverse=True)
    return [(p, round(float(s), 3)) for p, s in ranked[:top_k] if s > 0]
