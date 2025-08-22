from collections import Counter

def word_analyzer(text):

    words = text.lower().split()

    words = [w.strip(".,!?;:\"'()[]{}") for w in words if w.strip(".,!?;:\"'()[]{}")]

    total_words = len(words)

    freq = Counter(words)

    longest_word = max(words, key=len) if words else None

    top3 = freq.most_common(3)

    print("\n--- Word Analyzer Report ---")
    print("Total words:", total_words)
    print("Frequency of each word:", dict(freq))
    print("Longest word:", longest_word)
    print("Top 3 most frequent words:", top3)


paragraph = input("Enter a paragraph:\n")
word_analyzer(paragraph)
