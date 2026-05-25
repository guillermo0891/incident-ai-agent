from sentence_transformers import SentenceTransformer
from bertopic import BERTopic
from umap import UMAP
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import numpy as np

def build_topic_model(docs, embedding_model="paraphrase-multilingual-MiniLM-L12-v2", default_n_components=5):
    """
    Build BERTopic model with safe defaults for small corpora.
    Returns (topic_model or None, topics list, probs or None).
    """
    docs = [d for d in docs if isinstance(d, str) and d.strip()]
    n = len(docs)
    if n == 0:
        return None, [], None
    if n < 3:
        # not enough documents to build meaningful topics
        return None, [-1] * n, None

    # compute embeddings
    embedder = SentenceTransformer(embedding_model)
    embeddings = embedder.encode(docs, show_progress_bar=False)

    # choose n_components safely: must be < n
    n_components = min(default_n_components, max(1, n - 1))

    umap_model = UMAP(n_components=n_components, random_state=42)

    topic_model = BERTopic(umap_model=umap_model, language="multilingual", calculate_probabilities=True)

    try:
        topics, probs = topic_model.fit_transform(docs, embeddings)
        return topic_model, topics, probs
    except ValueError as e:
        # handle numeric/sparse eigenvalue issues: try reducing n_components and retry
        try:
            n_components = max(1, n_components - 1)
            umap_model = UMAP(n_components=n_components, random_state=42)
            topic_model = BERTopic(umap_model=umap_model, language="multilingual", calculate_probabilities=True)
            topics, probs = topic_model.fit_transform(docs, embeddings)
            return topic_model, topics, probs
        except Exception:
            # final fallback: return no topics
            return None, [-1] * n, None
    except Exception:
        return None, [-1] * n, None

def train_priority_classifier(df, target_col="prioridad"):
    df = df.dropna(subset=[target_col, "text"])
    X = df["text"]
    y = df[target_col]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    pipe = Pipeline([
        ("tfidf", TfidfVectorizer(max_features=10000, ngram_range=(1,2))),
        ("clf", LogisticRegression(max_iter=1000))
    ])
    pipe.fit(X_train, y_train)
    score = pipe.score(X_test, y_test)
    return pipe, score