"""Three sentiment models with one interface: a stub, VADER and RoBERTa.

A real service would load a file produced by training. The API only needs
`version` and `predict`, so the model can be swapped without changing routes.
"""

from functools import lru_cache

POSITIVE = {"good", "great", "love", "excellent", "happy"}
NEGATIVE = {"bad", "poor", "hate", "terrible", "sad"}


class StubModel:
    version = "stub-1"

    def predict(self, text: str) -> str:
        words = text.lower().split()
        score = sum(w in POSITIVE for w in words) - sum(w in NEGATIVE for w in words)
        if score > 0:
            return "positive"
        if score < 0:
            return "negative"
        return "neutral"


def load_model() -> StubModel:
    return StubModel()


class VaderModel:
    """Real lexicon model (vaderSentiment). Same interface: version + predict."""

    version = "vader-3.3.2"

    def __init__(self) -> None:
        from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

        self.analyzer = SentimentIntensityAnalyzer()

    def predict(self, text: str) -> str:
        score = self.analyzer.polarity_scores(text)["compound"]  # -1 .. +1
        if score >= 0.05:  # thresholds recommended by the VADER authors
            return "positive"
        if score <= -0.05:
            return "negative"
        return "neutral"


HF_MODEL = "cardiffnlp/twitter-roberta-base-sentiment-latest"
HF_REVISION = "3216a57f2a0d9c45a2e6c20157c20c49fb4bf9c7"  # pinned: same weights every deploy


class HFModel:
    """Transformer (RoBERTa) from the Hugging Face Hub. Labels: negative, neutral, positive."""

    version = f"roberta-sentiment-{HF_REVISION[:7]}"

    def __init__(self) -> None:
        from transformers import pipeline  # heavy import, only when this model is built

        self.clf = pipeline("sentiment-analysis", model=HF_MODEL, revision=HF_REVISION)

    def predict(self, text: str) -> str:
        # the 1000-character API limit is not a token limit: emojis can exceed the model's 512 tokens
        return self.clf(text, truncation=True, max_length=512)[0]["label"]


@lru_cache  # ponytail: one copy per process; tests start the app many times, load costs ~4 s
def load_hf_model() -> HFModel:
    return HFModel()
