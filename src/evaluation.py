import numpy as np
from collections import Counter
import math

def precision_recall(retrieved_docs, relevant_docs):
    retrieved_set = set(retrieved_docs)
    relevant_set = set(relevant_docs)

    true_positive = len(retrieved_set & relevant_set)

    precision = true_positive / len(retrieved_set) if retrieved_set else 0
    recall = true_positive / len(relevant_set) if relevant_set else 0

    return precision, recall


def f1_score(precision, recall):
    if precision + recall == 0:
        return 0
    return 2 * (precision * recall) / (precision + recall)


def shannon_entropy(results):
    """
    Shannon Entropy digunakan sebagai analisis tambahan
    untuk melihat distribusi hasil pencarian,
    bukan sebagai metrik utama IR.
    """
    if not results:
        return 0

    counts = Counter(results)
    total = sum(counts.values())

    entropy = 0
    for count in counts.values():
        p = count / total
        entropy -= p * math.log2(p)

    return entropy
