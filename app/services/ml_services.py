import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib
from pathlib import Path
from app.utils.logger import get_logger
from app.utils.exceptions import PredictionError

logger = get_logger(__name__)

BASE_DIR = Path(__file__).resolve().parent.parent.parent

DATA_PATH = BASE_DIR / "data" / "ticket_classification_dataset.csv"
MODEL_PATH = BASE_DIR / "saved_models" / "ticket_model.pkl"


def _load_data():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found at {DATA_PATH}")
    return pd.read_csv(DATA_PATH)


def train_model():
    df = _load_data()
    X = df["ticket_text"]
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("clf", LogisticRegression())
    ])

    pipeline.fit(X_train, y_train)
    return pipeline


def save_model(model):
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    logger.info("Model saved successfully")


if __name__ == "__main__":
    model = train_model()
    save_model(model)


def load_model():
    if not MODEL_PATH.exists():
        logger.info("No saved model found, training a new model...")
        model = train_model()
        save_model(model)
    return joblib.load(MODEL_PATH)


loaded_model = load_model()


def predict_ticket(text: str):
    logger.info(f"Predicting ticket: {text}")
    try:
        prediction = loaded_model.predict([text])[0]
        logger.info(f"Prediction result: {prediction}")
        return prediction
    except Exception as e:
        logger.error(f"Error during prediction: {e}")
        raise PredictionError(str(e))