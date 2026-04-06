import math
import re
from collections import Counter, defaultdict


def tokenize(text):
    return re.findall(r"[a-z0-9']+", text.lower())


class NaiveBayesTextAI:
    def __init__(self):
        self.label_counts = Counter()
        self.word_counts = defaultdict(Counter)
        self.total_words_per_label = Counter()
        self.vocab = set()
        self.trained = False

    def train(self, samples):
        for text, label in samples:
            tokens = tokenize(text)
            self.label_counts[label] += 1
            for token in tokens:
                self.word_counts[label][token] += 1
                self.total_words_per_label[label] += 1
                self.vocab.add(token)
        self.trained = True

    def predict(self, text):
        if not self.trained:
            raise RuntimeError("Model is not trained yet.")

        tokens = tokenize(text)
        labels = list(self.label_counts.keys())
        total_docs = sum(self.label_counts.values())
        vocab_size = len(self.vocab) if self.vocab else 1

        scores = {}
        for label in labels:
            # log(P(label))
            log_prob = math.log(self.label_counts[label] / total_docs)

            # add log(P(word|label)) for each token with Laplace smoothing
            for token in tokens:
                token_count = self.word_counts[label][token]
                denom = self.total_words_per_label[label] + vocab_size
                log_prob += math.log((token_count + 1) / denom)

            scores[label] = log_prob

        best_label = max(scores, key=scores.get)
        confidences = self._softmax(scores)
        return best_label, scores, confidences

    @staticmethod
    def _softmax(log_scores):
        # Convert log-scores into normalized probabilities.
        max_score = max(log_scores.values())
        exp_scores = {k: math.exp(v - max_score) for k, v in log_scores.items()}
        total = sum(exp_scores.values())
        return {k: exp_scores[k] / total for k in exp_scores}


def main():
    # Tiny starter dataset. You can add your own examples here.
    training_data = [
        ("this movie is amazing and fun", "positive"),
        ("great acting and excellent story", "positive"),
        ("i love this so much", "positive"),
        ("i am super cool", "positive"),
        ("you are awesome", "positive"),
        ("that is wonderful", "positive"),
        ("i feel happy today", "positive"),
        ("this is really good", "positive"),
        ("you did a great job", "positive"),
        ("fantastic work", "positive"),
        ("this is boring and bad", "negative"),
        ("terrible plot and awful acting", "negative"),
        ("i hate this", "negative"),
        ("this is horrible", "negative"),
        ("i feel sad today", "negative"),
        ("that was a bad idea", "negative"),
        ("you are annoying", "negative"),
        ("this is the worst", "negative"),
        ("awful experience", "negative"),
    ]

    ai = NaiveBayesTextAI()
    ai.train(training_data)

    print("Simple AI Text Classifier")
    print("Type a sentence and I will classify it as positive or negative.")
    print("Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "quit":
            print("Bye!")
            break
        if not user_input:
            print("Please type a sentence.\n")
            continue

        label, scores, confidences = ai.predict(user_input)
        confidence_percent = confidences[label] * 100
        print(f"AI: {label} ({confidence_percent:.1f}% confidence)")
        print(f"Scores: {scores}")
        print(f"Probabilities: {confidences}\n")


if __name__ == "__main__":
    main()
