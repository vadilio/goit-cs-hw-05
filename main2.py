import requests
import matplotlib.pyplot as plt
from collections import defaultdict, Counter
import re
import argparse
import logging

# ---------- MAPREDUCE ----------


def map_function(text):
    words = re.findall(r'\b\w+\b', text.lower())
    return [(word, 1) for word in words]


def shuffle_function(mapped_data):
    shuffled = defaultdict(list)
    for word, count in mapped_data:
        shuffled[word].append(count)
    return shuffled


def reduce_function(shuffled_data):
    reduced = {word: sum(counts) for word, counts in shuffled_data.items()}
    return reduced

# ---------- ВІЗУАЛІЗАЦІЯ ----------


def visualize_top_words(word_freq, top_n=20):
    top_words = Counter(word_freq).most_common(top_n)
    words, freqs = zip(*top_words)

    plt.figure(figsize=(12, 6))
    plt.bar(words, freqs, color='skyblue')
    plt.xticks(rotation=45)
    plt.xlabel("Слова")
    plt.ylabel("Частота")
    plt.title(f"Топ {top_n} найчастіше вживаних слів")
    plt.tight_layout()
    plt.show()

# ---------- ГОЛОВНА ЧАСТИНА ----------


def main():
    parser = argparse.ArgumentParser(
        description="Аналіз частоти слів з використанням MapReduce.")
    parser.add_argument("url", type=str, help="URL текстового файлу")
    args = parser.parse_args()

    try:
        response = requests.get(args.url)
        response.raise_for_status()
        text = response.text
    except Exception as e:
        logging.error(f"Не вдалося завантажити текст: {e}")
        return

    # MapReduce
    mapped = map_function(text)
    shuffled = shuffle_function(mapped)
    reduced = reduce_function(shuffled)

    # Візуалізація
    visualize_top_words(reduced)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
