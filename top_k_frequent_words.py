"""
Top-K Frequent Words using a min-heap of size k.

Idea:
  1. Count every word with collections.Counter.
  2. Keep a min-heap that holds at most k words.
     The root is always the "weakest" of the current top-k.
  3. For each new word: if the heap has fewer than k items, push it.
     Otherwise, if the new word is stronger than the root, replace the root.
  4. At the end, pop everything and reverse to get the answer.

Ranking: higher count is better; if counts tie, alphabetically smaller word is better.

Time:  O(n + m log k)   (n = number of words, m = number of distinct words)
Space: O(m + k)
"""

import heapq
import re
import sys
from collections import Counter


class Entry:
    """Heap item. 'Smaller' means weaker, so the weakest word sits at the root."""

    def __init__(self, count, word):
        self.count = count
        self.word = word

    def __lt__(self, other):
        if self.count != other.count:
            return self.count < other.count
        # same count: the alphabetically LARGER word is weaker
        return self.word > other.word


def tokenize(text):
    return re.findall(r"[a-z']+", text.lower())


def top_k_frequent(text, k):
    counts = Counter(tokenize(text))
    heap = []

    for word, count in counts.items():
        entry = Entry(count, word)
        if len(heap) < k:
            heapq.heappush(heap, entry)
        elif heap[0] < entry:
            heapq.heapreplace(heap, entry)  # pop root + push new, in one step

    result = []
    while heap:
        e = heapq.heappop(heap)
        result.append((e.word, e.count))
    result.reverse()  # strongest first
    return result


if __name__ == "__main__":
    if len(sys.argv) >= 3:
        # usage: python top_k_frequent_words.py file.txt 5
        with open(sys.argv[1], encoding="utf-8") as f:
            text = f.read()
        k = int(sys.argv[2])
    else:
        text = """
        the quick brown fox jumps over the lazy dog the dog barks and the fox runs
        a heap is a tree and a heap sort uses a heap to sort an array in place
        """
        k = 4

    print(f"Top {k} frequent words:")
    for rank, (word, count) in enumerate(top_k_frequent(text, k), start=1):
        print(f"{rank}. {word:<10} {count}")

    # sanity check against a plain sort
    expected = sorted(Counter(tokenize(text)).items(), key=lambda p: (-p[1], p[0]))[:k]
    assert top_k_frequent(text, k) == expected, "heap result differs from sorted result!"
    print("\nVerified against sorted(): OK")
