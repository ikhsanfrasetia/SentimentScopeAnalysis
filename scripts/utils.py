from textblob import TextBlob

try:
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
    VADER_ANALYZER = SentimentIntensityAnalyzer()
    VADER_AVAILABLE = True
except ImportError:
    VADER_ANALYZER = None
    VADER_AVAILABLE = False


def analyze_sentiment(text: str, threshold: float = 0.0) -> str:
    """
    Analyze sentiment of text using TextBlob

    Args:
        text: Input text to analyze
        threshold: Polarity threshold for classification (default: 0.0)

    Returns:
        Sentiment classification: "Positive", "Negative", or "Neutral"
    """
    try:
        blob = TextBlob(str(text))
        polarity = blob.sentiment.polarity

        if polarity > threshold:
            return "Positive"
        elif polarity < -threshold:
            return "Negative"
        else:
            return "Neutral"
    except Exception as e:
        # Return neutral for any processing errors
        return "Neutral"


def analyze_sentiment_vader(text: str) -> str:
    """Analyze sentiment using VADER sentiment intensity scoring."""
    if not VADER_AVAILABLE or VADER_ANALYZER is None:
        raise ImportError(
            "VADER sentiment engine is not available. "
            "Install vaderSentiment with 'pip install vaderSentiment' to use this engine."
        )

    try:
        score = VADER_ANALYZER.polarity_scores(str(text))["compound"]
        if score >= 0.05:
            return "Positive"
        elif score <= -0.05:
            return "Negative"
        else:
            return "Neutral"
    except Exception:
        return "Neutral"


def analyze_sentiment_custom(text: str, positive_words=None, negative_words=None) -> str:
    """
    Analyze sentiment using custom keyword-based criteria

    Args:
        text: Input text to analyze
        positive_words: List of positive keywords
        negative_words: List of negative keywords

    Returns:
        Sentiment classification: "Positive", "Negative", or "Neutral"
    """
    if positive_words is None:
        positive_words = ["good", "great", "excellent", "amazing", "love", "best", "perfect", "awesome"]
    if negative_words is None:
        negative_words = ["bad", "terrible", "awful", "hate", "worst", "poor", "horrible", "disappointed"]

    text_lower = str(text).lower()

    positive_count = sum(1 for word in positive_words if word in text_lower)
    negative_count = sum(1 for word in negative_words if word in text_lower)

    if positive_count > negative_count:
        return "Positive"
    elif negative_count > positive_count:
        return "Negative"
    else:
        return "Neutral"
