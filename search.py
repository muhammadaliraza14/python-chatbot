import os
from preprocess import preprocess


def load_documents(folder_path):
    documents = {}

    contents = os.listdir(folder_path)

    for file in contents:
        if file.endswith(".txt"):
            full_path = os.path.join(folder_path, file)

            with open(full_path, "r", encoding="utf-8") as f:
                data = f.read()

            documents[file] = data

    return documents


def score_document(query_tokens, doc_tokens):
    score = 0
    for word in query_tokens:
        score += doc_tokens.count(word)
    return score


def search(query, documents):
    query_tokens = preprocess(query)
    results = []

    for filename, content in documents.items():
        doc_tokens = preprocess(content)
        score = score_document(query_tokens, doc_tokens)
        results.append((filename, score))

    # sort by score descending
    def get_second_item(x):
        return x[1]

    results = sorted(results, key=get_second_item, reverse=True)

    return results



