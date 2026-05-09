import os
import sys
import argparse
import logging
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from utils import analyze_sentiment, analyze_sentiment_custom, analyze_sentiment_vader

def setup_logging(log_level, log_file):
    """Setup logging configuration"""
    numeric_level = getattr(logging, log_level.upper(), None)
    if not isinstance(numeric_level, int):
        raise ValueError(f'Invalid log level: {log_level}')

    logging.basicConfig(
        level=numeric_level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler(sys.stdout)
        ]
    )


def load_data(input_file, max_rows=None):
    """Load dataset from CSV file"""
    try:
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"Input file not found: {input_file}")

        logging.info(f"Loading data from {input_file}")
        df = pd.read_csv(input_file, quotechar='"', escapechar='\\', encoding='latin1', on_bad_lines='skip', nrows=max_rows)

        if df.empty:
            raise ValueError("Dataset is empty")

        logging.info(f"Loaded {len(df)} records")
        logging.info(f"Available columns: {df.columns.tolist()}")

        return df

    except Exception as e:
        logging.error(f"Error loading data: {str(e)}")
        raise

DEFAULT_REVIEW_COLS = [
    "review", "reviews", "comment", "comments", "body", "content", "feedback", "text",
]
DEFAULT_SUMMARY_COLS = [
    "summary", "title", "headline", "subject", "topic",
]
DEFAULT_TEXT_COLS = [
    "text", "review", "comment", "body", "content", "feedback", "description",
]

def find_column(df, candidates):
    lower_map = {col.lower(): col for col in df.columns}
    for candidate in candidates:
        if candidate in lower_map:
            return lower_map[candidate]
    return None

def preprocess_reviews(df, summary_col=None, text_col=None, review_col=None):
    """Build a review column based on available dataset columns."""
    try:
        logging.info("Preprocessing reviews...")

        if review_col:
            if review_col not in df.columns:
                raise ValueError(f"Required column '{review_col}' not found")
            df["review"] = df[review_col].astype(str)
            logging.info(f"Using review column: {review_col}")

        elif summary_col in df.columns and text_col in df.columns and summary_col != text_col:
            df["review"] = df[summary_col].astype(str) + " " + df[text_col].astype(str)
            logging.info(f"Using summary + text columns: {summary_col}, {text_col}")

        elif summary_col in df.columns:
            df["review"] = df[summary_col].astype(str)
            logging.info(f"Using summary-only column: {summary_col}")

        elif text_col in df.columns:
            df["review"] = df[text_col].astype(str)
            logging.info(f"Using text-only column: {text_col}")

        else:
            detected_review = find_column(df, DEFAULT_REVIEW_COLS)
            detected_summary = find_column(df, DEFAULT_SUMMARY_COLS)
            detected_text = find_column(df, DEFAULT_TEXT_COLS)

            if detected_review:
                df["review"] = df[detected_review].astype(str)
                logging.info(f"Auto-detected review column: {detected_review}")
            elif detected_summary and detected_text and detected_summary != detected_text:
                df["review"] = df[detected_summary].astype(str) + " " + df[detected_text].astype(str)
                logging.info(f"Auto-detected summary + text columns: {detected_summary}, {detected_text}")
            elif detected_text:
                df["review"] = df[detected_text].astype(str)
                logging.info(f"Auto-detected text-only column: {detected_text}")
            elif detected_summary:
                df["review"] = df[detected_summary].astype(str)
                logging.info(f"Auto-detected summary-only column: {detected_summary}")
            else:
                raise ValueError(
                    "Could not detect review, summary, or text columns. "
                    "Please provide --review-col, --summary-col, or --text-col."
                )

        # Remove empty reviews
        df = df[df["review"].str.strip() != ""].copy()

        if df.empty:
            raise ValueError("No valid reviews after preprocessing")

        logging.info(f"Preprocessed {len(df)} reviews")
        logging.info(f"Sample review: {df['review'].iloc[0][:100]}...")

        return df

    except Exception as e:
        logging.error(f"Error preprocessing reviews: {str(e)}")
        raise

def analyze_sentiments(df, threshold, engine="textblob", use_custom=False, positive_words=None, negative_words=None):
    """Analyze sentiment for all reviews"""
    try:
        logging.info("Analyzing sentiments...")

        if engine == "fast":
            logging.info("Using fast keyword-based sentiment analysis")
            df["Sentiment"] = df["review"].apply(lambda x: analyze_sentiment_custom(x, positive_words, negative_words))
        elif engine == "vader":
            logging.info("Using VADER sentiment analysis")
            df["Sentiment"] = df["review"].apply(analyze_sentiment_vader)
        elif use_custom:
            logging.info("Using custom keyword-based sentiment analysis")
            df["Sentiment"] = df["review"].apply(lambda x: analyze_sentiment_custom(x, positive_words, negative_words))
        else:
            logging.info(f"Using TextBlob sentiment analysis with threshold {threshold}")
            df["Sentiment"] = df["review"].apply(lambda x: analyze_sentiment(x, threshold))

        sentiment_counts = df["Sentiment"].value_counts()
        logging.info("Sentiment distribution:")
        for sentiment, count in sentiment_counts.items():
            logging.info(f"  {sentiment}: {count}")

        return df, sentiment_counts

    except Exception as e:
        logging.error(f"Error analyzing sentiments: {str(e)}")
        raise

def save_results(df, output_file):
    """Save results to CSV file"""
    try:
        logging.info(f"Saving results to {output_file}")
        df.to_csv(output_file, index=False)
        logging.info("Results saved successfully")

    except Exception as e:
        logging.error(f"Error saving results: {str(e)}")
        raise

def create_sentiment_chart(sentiment_counts, chart_file):
    """Create sentiment distribution chart"""
    try:
        logging.info(f"Creating sentiment chart: {chart_file}")

        plt.figure(figsize=(8, 6))
        ax = sentiment_counts.plot(kind="bar", color=["green", "red", "gray"])
        plt.title("Sentiment Distribution of Reviews")
        plt.xlabel("Sentiment")
        plt.ylabel("Count")
        plt.xticks(rotation=0)

        # Add value labels on each bar
        for p in ax.patches:
            ax.annotate(str(int(p.get_height())),
                        (p.get_x() + p.get_width() / 2., p.get_height()),
                        ha='center', va='bottom', fontsize=10)

        plt.tight_layout()
        plt.savefig(chart_file, dpi=300, bbox_inches='tight')
        plt.close()

        logging.info("Sentiment chart created successfully")

    except Exception as e:
        logging.error(f"Error creating sentiment chart: {str(e)}")
        raise

def create_wordcloud(df, wordcloud_file):
    """Create word cloud from reviews"""
    try:
        logging.info(f"Creating word cloud: {wordcloud_file}")

        # Combine all reviews
        text = " ".join(review for review in df["review"].astype(str))

        # Create word cloud
        wordcloud = WordCloud(width=800, height=400, background_color='white',
                            max_words=200, contour_width=3, contour_color='steelblue')

        wordcloud.generate(text)

        # Save word cloud
        plt.figure(figsize=(10, 5))
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis("off")
        plt.title("Word Cloud of Reviews")
        plt.tight_layout()
        plt.savefig(wordcloud_file, dpi=300, bbox_inches='tight')
        plt.close()

        logging.info("Word cloud created successfully")

    except Exception as e:
        logging.error(f"Error creating word cloud: {str(e)}")
        raise

def main():
    parser = argparse.ArgumentParser(description="NLP Sentiment Analysis Pipeline")
    parser.add_argument("--input", "-i", default="data/reviews.csv",
                       help="Input CSV file path (default: data/reviews.csv)")
    parser.add_argument("--output", "-o", default="output/results.csv",
                       help="Output CSV file path (default: output/results.csv)")
    parser.add_argument("--chart", "-c", default="output/sentiment_chart.png",
                       help="Sentiment chart output path (default: output/sentiment_chart.png)")
    parser.add_argument("--wordcloud", "-w", default="output/wordcloud.png",
                       help="Word cloud output path (default: output/wordcloud.png)")
    parser.add_argument("--summary-col", default="Summary",
                       help="Summary column name (default: Summary)")
    parser.add_argument("--text-col", default="Text",
                       help="Text column name (default: Text)")
    parser.add_argument("--review-col", default=None,
                       help="Review column name if dataset already has a single review column")
    parser.add_argument("--threshold", "-t", type=float, default=0.0,
                       help="Sentiment threshold (default: 0.0)")
    parser.add_argument("--engine", default="textblob",
                       choices=["textblob", "vader", "fast"],
                       help="Sentiment engine to use (default: textblob)")
    parser.add_argument("--fast-mode", action="store_true",
                       help="Shortcut to use fast keyword-based sentiment analysis")
    parser.add_argument("--use-custom-sentiment", action="store_true",
                       help="Use custom keyword-based sentiment analysis instead of TextBlob")
    parser.add_argument("--positive-words", nargs="*", default=None,
                       help="Custom positive words (space separated)")
    parser.add_argument("--negative-words", nargs="*", default=None,
                       help="Custom negative words (space separated)")
    parser.add_argument("--log-level", default="INFO",
                       choices=["DEBUG", "INFO", "WARNING", "ERROR"],
                       help="Logging level (default: INFO)")
    parser.add_argument("--max-rows", type=int, default=None,
                       help="Maximum number of rows to process (default: all)")
    parser.add_argument("--log-file", default="output/analysis.log",
                       help="Log file path (default: output/analysis.log)")

    args = parser.parse_args()

    try:
        # Setup logging
        setup_logging(args.log_level, args.log_file)

        # Ensure output directory exists
        output_dir = os.path.dirname(args.output)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)
            logging.info(f"Created output directory: {output_dir}")

        # Load data
        df = load_data(args.input, args.max_rows)

        # Preprocess
        df = preprocess_reviews(df, args.summary_col, args.text_col, args.review_col)

        engine = "fast" if args.fast_mode else args.engine
        # Analyze sentiments
        df, sentiment_counts = analyze_sentiments(
            df,
            args.threshold,
            engine,
            args.use_custom_sentiment,
            args.positive_words,
            args.negative_words,
        )

        # Save results
        save_results(df, args.output)

        # Create visualizations
        create_sentiment_chart(sentiment_counts, args.chart)
        create_wordcloud(df, args.wordcloud)

        logging.info("Analysis completed successfully!")

    except Exception as e:
        logging.error(f"Analysis failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
