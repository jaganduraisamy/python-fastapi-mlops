"""Accuracy of each model on hand-labeled sentences. No server needed.

Run: python 07_mlops_serving/score.py

ponytail: 24 hand-written examples show behaviour, not real accuracy. Replace
EXAMPLES with a few hundred labeled rows from your own traffic before deciding.
"""

from model import VaderModel, load_hf_model, load_model

EXAMPLES = [
    # plain positive
    ("great product", "positive"),
    ("I love this phone", "positive"),
    ("excellent service, very happy", "positive"),
    ("works perfectly and arrived early", "positive"),
    ("best purchase I made this year", "positive"),
    # plain negative
    ("terrible service", "negative"),
    ("I hate the new update", "negative"),
    ("poor quality, broke in a day", "negative"),
    ("waste of money", "negative"),
    ("the app keeps crashing", "negative"),
    # neutral
    ("the box arrived", "neutral"),
    ("it is a blue chair", "neutral"),
    ("I ordered it on Monday", "neutral"),
    ("the manual has ten pages", "neutral"),
    ("delivery is scheduled for Friday", "neutral"),
    # negation
    ("not good at all", "negative"),
    ("not bad, actually great", "positive"),
    ("I do not recommend it", "negative"),
    ("never had a single problem", "positive"),
    # sarcasm and mixed
    ("Oh great, it broke again", "negative"),
    ("fantastic, another delay", "negative"),
    ("good screen but the battery is awful", "negative"),
    ("I expected more", "negative"),
    ("this thing is sick, absolutely love it", "positive"),
]


def main() -> None:
    models = {"stub": load_model(), "vader": VaderModel(), "hf": load_hf_model()}
    predictions = {name: [m.predict(text) for text, _ in EXAMPLES] for name, m in models.items()}

    print(f"\n{'text':42} {'expected':9} " + " ".join(f"{name:10}" for name in models))
    for i, (text, expected) in enumerate(EXAMPLES):
        cells = []
        for name in models:
            got = predictions[name][i]
            cells.append(f"{got + ('' if got == expected else ' x'):10}")
        print(f"{text:42} {expected:9} " + " ".join(cells))

    print("\naccuracy")
    for name in models:
        correct = sum(got == want for got, (_, want) in zip(predictions[name], EXAMPLES))
        print(f"  {name:6} {correct:2}/{len(EXAMPLES)}  {correct / len(EXAMPLES):.0%}")


if __name__ == "__main__":
    main()
