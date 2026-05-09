import unittest
from scripts.utils import analyze_sentiment

class TestSentimentAnalysis(unittest.TestCase):

    def test_positive_sentiment(self):
        """Test positive sentiment detection"""
        text = "This product is amazing! I love it so much."
        result = analyze_sentiment(text)
        self.assertEqual(result, "Positive")

    def test_negative_sentiment(self):
        """Test negative sentiment detection"""
        text = "This is terrible. Worst purchase ever."
        result = analyze_sentiment(text)
        self.assertEqual(result, "Negative")

    def test_neutral_sentiment(self):
        """Test neutral sentiment detection"""
        text = "The product exists. It is a product."
        result = analyze_sentiment(text)
        self.assertEqual(result, "Neutral")

    def test_threshold_functionality(self):
        """Test that threshold parameter is accepted"""
        text = "This is amazing!"
        result_default = analyze_sentiment(text)
        result_threshold = analyze_sentiment(text, threshold=0.1)
        # Both should work without error
        self.assertIn(result_default, ["Positive", "Negative", "Neutral"])
        self.assertIn(result_threshold, ["Positive", "Negative", "Neutral"])

    def test_empty_text(self):
        """Test handling of empty text"""
        result = analyze_sentiment("")
        self.assertEqual(result, "Neutral")

    def test_none_text(self):
        """Test handling of None text"""
        result = analyze_sentiment(None)
        self.assertEqual(result, "Neutral")

    def test_numeric_text(self):
        """Test handling of numeric text"""
        result = analyze_sentiment("12345")
        self.assertEqual(result, "Neutral")

    def test_mixed_sentiment(self):
        """Test text with mixed positive and negative words"""
        text = "The product is good but the service is bad."
        result = analyze_sentiment(text)
        # Could be Positive, Negative, or Neutral depending on polarity
        self.assertIn(result, ["Positive", "Negative", "Neutral"])

if __name__ == '__main__':
    unittest.main()