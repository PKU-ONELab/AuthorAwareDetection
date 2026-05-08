import logging
import json
import pandas as pd
import os
import joblib
from argparse import ArgumentParser
import nltk
import optuna  # Import Optuna
import json
nltk.download('averaged_perceptron_tagger')
nltk.download('punkt')  # Ensure 'punkt' is downloaded for tokenization

from sklearn.model_selection import train_test_split, cross_val_score
import numpy as np
from tqdm import tqdm
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import classification_report
from sklearn.linear_model import (
    LogisticRegression,
    RidgeClassifier,
    SGDClassifier,
    Perceptron,
    PassiveAggressiveClassifier,
)
from sklearn.svm import SVC, LinearSVC, NuSVC
from sklearn.tree import DecisionTreeClassifier, ExtraTreeClassifier
from sklearn.ensemble import (
    RandomForestClassifier,
    GradientBoostingClassifier,
    AdaBoostClassifier,
    BaggingClassifier,
    ExtraTreesClassifier,
    VotingClassifier,
    StackingClassifier,
)
from sklearn.neighbors import KNeighborsClassifier, NearestCentroid
from sklearn.naive_bayes import MultinomialNB, BernoulliNB, GaussianNB, ComplementNB
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis
from sklearn.neural_network import MLPClassifier
from xgboost import XGBClassifier
from textstat import flesch_reading_ease, gunning_fog
from nltk import pos_tag, word_tokenize
from collections import Counter
from data_loader import TextClassificationDataset


class FeatureExtractor:
    """
    Extracts a set of linguistic features from text data and merges them into the dataframe.
    """
    def __init__(self, df=None, feature_file="extracted_features.pkl"):
        self.df = df
        self.feature_file = feature_file
        logging.info("Feature extraction initialized.")

    def extract_features_bulk(self):
        """
        Extracts features for a DataFrame containing multiple texts.
        """
        if self.df is None:
            raise ValueError("DataFrame is not provided for bulk feature extraction.")

        # Check if features are already saved
        if os.path.exists(self.feature_file):
            logging.info(f"Loading features from {self.feature_file}")
            features_df = joblib.load(self.feature_file)
            self.df = pd.concat([self.df, features_df], axis=1)
            return self.df

        logging.info("Starting feature extraction for all texts.")
        features_df = self._extract_features_series(self.df['text'])
        joblib.dump(features_df, self.feature_file)
        logging.info(f"Features saved to {self.feature_file}")

        # Add features to the dataframe
        self.df = pd.concat([self.df, features_df], axis=1)
        logging.info("Features added to DataFrame.")
        return self.df

    def extract_features_bulk_texts(self, texts):
        """
        Extracts features for a list of texts.
        Returns a DataFrame with the extracted features.
        """
        logging.info("Starting bulk feature extraction for multiple texts.")
        features_df = self._extract_features_series(pd.Series(texts))
        return features_df

    def extract_features_single_text(self, text):
        """
        Extracts features for a single text input.
        Returns a DataFrame with the extracted features.
        """
        logging.info("Starting feature extraction for a single text.")
        features_df = self._extract_features_series(pd.Series([text]))
        return features_df

    def _extract_features_series(self, text_series):
        """
        Helper method to extract features from a pandas Series of text entries.
        """
        def extract_features(text):
            if not text.strip():  # Check for empty or whitespace-only strings
                return [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

            tokens = word_tokenize(text)
            num_words = len(tokens)
            avg_word_length = sum(len(word) for word in tokens) / num_words if num_words > 0 else 0
            unique_words = len(set(tokens))
            char_count = len(text)
            sentence_count = text.count('.') + text.count('!') + text.count('?')

            # Handle potential NaN values from textstat functions
            try:
                reading_ease = flesch_reading_ease(text)
                if np.isnan(reading_ease):
                    reading_ease = 0
            except:
                reading_ease = 0

            try:
                fog_index = gunning_fog(text)
                if np.isnan(fog_index):
                    fog_index = 0
            except:
                fog_index = 0

            ttr = unique_words / num_words if num_words > 0 else 0

            tagged_words = pos_tag(tokens)
            pos_counts = Counter(tag for _, tag in tagged_words)
            noun_count = pos_counts.get('NN', 0) + pos_counts.get('NNS', 0)
            verb_count = pos_counts.get('VB', 0) + pos_counts.get('VBD', 0)
            adj_count = pos_counts.get('JJ', 0) + pos_counts.get('JJR', 0)

            # Avoid division by zero
            noun_ratio = noun_count / num_words if num_words else 0
            verb_ratio = verb_count / num_words if num_words else 0
            adj_ratio = adj_count / num_words if num_words else 0

            # Replace any NaN ratios with 0
            noun_ratio = noun_ratio if not np.isnan(noun_ratio) else 0
            verb_ratio = verb_ratio if not np.isnan(verb_ratio) else 0
            adj_ratio = adj_ratio if not np.isnan(adj_ratio) else 0

            return [
                num_words, avg_word_length, unique_words,
                char_count, sentence_count, reading_ease, fog_index,
                ttr, noun_ratio, verb_ratio, adj_ratio
            ]

        features = text_series.apply(extract_features)
        feature_columns = [
            'num_words', 'avg_word_length', 'unique_words', 'char_count',
            'sentence_count', 'reading_ease', 'fog_index', 'ttr',
            'noun_ratio', 'verb_ratio', 'adj_ratio'
        ]
        features_df = pd.DataFrame(features.tolist(), columns=feature_columns)

        # Check for any NaN values in the extracted features
        nan_counts = features_df.isnull().sum()
        if nan_counts.any():
            logging.warning(f"NaN values detected in extracted features:\n{nan_counts}")
            features_df = features_df.fillna(0)
            logging.info("Filled NaN values in extracted features with 0.")
        else:
            logging.info("No NaN values detected in extracted features.")

        return features_df


class ModelManager:
    """
    Manages saving and loading of trained machine learning models and other artifacts.
    """
    def __init__(self, model_dir="models"):
        self.model_dir = model_dir
        if not os.path.exists(self.model_dir):
            os.makedirs(self.model_dir)
        logging.info("ModelManager initialized.")

    def save_model(self, model, filename):
        path = os.path.join(self.model_dir, filename)
        logging.info("Saving model %s to %s", model.__class__.__name__, path)
        joblib.dump(model, path)

    def load_model(self, filename):
        path = os.path.join(self.model_dir, filename)
        logging.info("Loading model from %s", path)
        return joblib.load(path)


class ClassicalModelTrainer:
    """
    Trains and evaluates classical machine learning models for text classification.
    """
    def __init__(self, df, hyperparams_file="hyperparameters.json", models=None):
        self.df = df
        self.model_manager = ModelManager()
        self.hyperparams_file = hyperparams_file
        self.hyperparams = self.load_hyperparams()
        if models is not None:
            self.models = models
        else:
            self.models = [
                LogisticRegression(max_iter=1000),
                XGBClassifier(use_label_encoder=False, eval_metric='logloss'),
                SVC(probability=True),
                LinearSVC(max_iter=10000),
                DecisionTreeClassifier(),
                RandomForestClassifier(),
                GradientBoostingClassifier(),
                AdaBoostClassifier(),
                BaggingClassifier(),
                ExtraTreesClassifier(),
                KNeighborsClassifier(),
                NearestCentroid(),
                RidgeClassifier(),
                SGDClassifier(),
                Perceptron(),
                PassiveAggressiveClassifier(),
                MLPClassifier(max_iter=1000),
                LinearDiscriminantAnalysis(),
                QuadraticDiscriminantAnalysis(),
                MultinomialNB(),
                BernoulliNB(),
                GaussianNB(),
                ComplementNB(),
                ExtraTreeClassifier(),
                VotingClassifier(
                    estimators=[
                        ('lr', LogisticRegression(max_iter=1000)),
                        ('rf', RandomForestClassifier()),
                        ('svc', SVC(probability=True))
                    ],
                    voting='hard'
                ),
                StackingClassifier(
                    estimators=[
                        ('lr', LogisticRegression(max_iter=1000)),
                        ('rf', RandomForestClassifier()),
                        ('svc', SVC(probability=True))
                    ],
                    final_estimator=GradientBoostingClassifier()
                ),
                NuSVC(probability=True),
            ]
        logging.info("Initialized ClassicalModelTrainer with %d models.", len(self.models))
        self.X_train, self.X_test, self.y_train, self.y_test = None, None, None, None
        self.tfidf_vectorizer = None

    def load_hyperparams(self):
        """
        Loads hyperparameter configurations from an external JSON file.
        """
        if not os.path.exists(self.hyperparams_file):
            logging.error(f"Hyperparameter configuration file {self.hyperparams_file} not found.")
            return {}
        with open(self.hyperparams_file, 'r') as f:
            hyperparams = json.load(f)
        logging.info(f"Loaded hyperparameter configurations for {len(hyperparams)} models.")
        return hyperparams

    def prepare_data(self):
        logging.info("Preparing training and testing data.")
        # Initialize and fit the TF-IDF vectorizer
        self.tfidf_vectorizer = TfidfVectorizer(max_features=5000)
        tfidf_features = self.tfidf_vectorizer.fit_transform(self.df['text']).toarray()
        tfidf_df = pd.DataFrame(tfidf_features, columns=self.tfidf_vectorizer.get_feature_names_out())

        # Define all extracted features to be included
        extracted_features = [
            'num_words', 'avg_word_length', 'unique_words', 'char_count',
            'sentence_count', 'reading_ease', 'fog_index', 'ttr',
            'noun_ratio', 'verb_ratio', 'adj_ratio'
        ]

        # Check if all extracted features are present
        missing_features = set(extracted_features) - set(self.df.columns)
        if missing_features:
            logging.error(f"The following extracted features are missing from the DataFrame: {missing_features}")
            raise ValueError(f"Missing features: {missing_features}")

        # Concatenate extracted features with TF-IDF features
        X = pd.concat([self.df[extracted_features], tfidf_df], axis=1)
        y = self.df['label']

        # Check for any NaN values in X
        nan_counts = X.isnull().sum()
        if nan_counts.any():
            logging.warning(f"NaN values detected in feature set:\n{nan_counts}")
            # Fill NaNs with 0
            X = X.fillna(0)
            logging.info("Filled NaN values in feature set with 0.")
        else:
            logging.info("No NaN values detected in feature set.")

        # Additional verification
        if X.isnull().values.any():
            logging.error("NaNs still present in feature set after filling.")
            raise ValueError("NaNs present in feature set even after filling.")
        else:
            logging.info("No NaNs present in feature set after filling.")

        # Split the data
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        logging.info(
            "Data preparation completed. Training data size: %d, Testing data size: %d.",
            len(self.X_train), len(self.X_test)
        )

        # Save the TF-IDF vectorizer for future use
        self.model_manager.save_model(self.tfidf_vectorizer, "tfidf_vectorizer.pkl")
        logging.info("TF-IDF vectorizer saved.")

    def train_models(self):
        for model in tqdm(self.models, desc="Training Models"):
            logging.info("Training %s", model.__class__.__name__)
            try:
                model.fit(self.X_train, self.y_train)
                self.evaluate_model(model)
                # Save each trained model
                model_filename = f"{model.__class__.__name__}.pkl"
                self.model_manager.save_model(model, model_filename)
            except Exception as e:
                logging.error("Failed to train %s: %s", model.__class__.__name__, str(e))

    def evaluate_model(self, model):
        try:
            y_pred = model.predict(self.X_test)
            logging.info("Evaluating model: %s", model.__class__.__name__)
            report = classification_report(self.y_test, y_pred)
            logging.info("\n%s", report)
        except Exception as e:
            logging.error("Failed to evaluate %s: %s", model.__class__.__name__, str(e))

    def tune_all_models(self, n_trials=50):
        """
        Tunes hyperparameters for all models based on external configuration using Optuna.
        """
        logging.info("Starting hyperparameter tuning for all models.")
        for model in tqdm(self.models, desc="Tuning Hyperparameters"):
            model_name = model.__class__.__name__
            if model_name not in self.hyperparams:
                logging.warning(f"No hyperparameter configuration found for {model_name}. Skipping tuning.")
                continue

            logging.info(f"Starting hyperparameter tuning for {model_name}")
            try:
                hyperparam_config = self.hyperparams[model_name]
                tuned_model = self.optimize_hyperparameters(model, hyperparam_config, n_trials)
                self.evaluate_model(tuned_model)
                # Save the tuned model
                tuned_model_filename = f"tuned_{model_name}.pkl"
                self.model_manager.save_model(tuned_model, tuned_model_filename)
                logging.info(f"Tuned model saved as {tuned_model_filename}")
            except Exception as e:
                logging.error(f"Failed to tune {model_name}: {e}")

    def optimize_hyperparameters(self, model, hyperparam_config, n_trials=50):
        """
        Uses Optuna to optimize hyperparameters for a given model based on the provided configuration.
        """
        def objective(trial):
            params = {}
            for param, config in hyperparam_config.items():
                if config['type'] == 'loguniform':
                    params[param] = trial.suggest_loguniform(param, config['low'], config['high'])
                elif config['type'] == 'uniform':
                    params[param] = trial.suggest_uniform(param, config['low'], config['high'])
                elif config['type'] == 'int':
                    params[param] = trial.suggest_int(param, config['low'], config['high'])
                elif config['type'] == 'categorical':
                    params[param] = trial.suggest_categorical(param, config['choices'])
                else:
                    logging.warning(f"Unknown hyperparameter type {config['type']} for parameter {param}. Skipping.")

            try:
                model.set_params(**params)
            except Exception as e:
                logging.error(f"Error setting parameters {params} for {model.__class__.__name__}: {e}")
                return 0  # Assign a bad score if parameters are invalid

            # Perform cross-validation
            try:
                score = cross_val_score(model, self.X_train, self.y_train, cv=3, scoring='accuracy').mean()
            except Exception as e:
                logging.error(f"Error during cross-validation for {model.__class__.__name__}: {e}")
                score = 0  # Assign a bad score if cross-validation fails

            return score

        study = optuna.create_study(direction='maximize')
        study.optimize(objective, n_trials=n_trials)

        logging.info(f"Best trial for {model.__class__.__name__}:")
        logging.info(f"  Value: {study.best_trial.value}")
        logging.info(f"  Params: {study.best_trial.params}")

        # Set the model with best hyperparameters
        try:
            model.set_params(**study.best_trial.params)
        except Exception as e:
            logging.error(f"Error setting best parameters for {model.__class__.__name__}: {e}")

        return model

    def predict_texts(self, model, texts, output_file, existing_feature_file=None):
        """
        Predicts the classification of multiple text inputs using the provided model.
        Saves the results to the specified output file.

        If 'existing_feature_file' is provided and exists, the method will load
        the pre-extracted features from that file instead of extracting again.
        """
        try:
            if existing_feature_file and os.path.exists(existing_feature_file):
                logging.info(f"Loading existing extracted features from {existing_feature_file}")
                features_df = joblib.load(existing_feature_file)
            else:
                # Extract features for all texts
                logging.info("Extracting features for all input texts.")
                feature_extractor = FeatureExtractor()
                features_df = feature_extractor.extract_features_bulk_texts(texts)

                # If we have a valid path to save features, do it
                if existing_feature_file:
                    joblib.dump(features_df, existing_feature_file)
                    logging.info(f"Features saved to {existing_feature_file}")

            # Load the saved TF-IDF vectorizer
            tfidf_vectorizer = self.model_manager.load_model("tfidf_vectorizer.pkl")

            # Vectorize the texts using the loaded TF-IDF vectorizer
            logging.info("Vectorizing input texts using TF-IDF vectorizer.")
            tfidf_features = tfidf_vectorizer.transform(texts).toarray()
            tfidf_df = pd.DataFrame(tfidf_features, columns=tfidf_vectorizer.get_feature_names_out())

            # Define all extracted features to be included
            extracted_features = [
                'num_words', 'avg_word_length', 'unique_words', 'char_count',
                'sentence_count', 'reading_ease', 'fog_index', 'ttr',
                'noun_ratio', 'verb_ratio', 'adj_ratio'
            ]

            # Concatenate extracted features with TF-IDF features
            logging.info("Concatenating extracted features with TF-IDF features.")
            features = pd.concat([features_df[extracted_features], tfidf_df], axis=1)

            # Ensure the feature set matches the training feature set
            logging.info("Making predictions.")
            predictions = model.predict(features)

            # Map numerical predictions to labels (assuming 0: AI-generated, 1: Human-written)
            prediction_labels = ["AI-generated" if pred == 0 else "Human-written" for pred in predictions]

            # Save results to a CSV file
            logging.info(f"Saving predictions to {output_file}")
            df_output = pd.DataFrame({
                'text': texts,
                'prediction': prediction_labels
            })
            df_output.to_csv(output_file, index=False)
            logging.info("Predictions saved successfully.")
        except Exception as e:
            logging.error("Failed to predict texts: %s", str(e))


def main(args):
    if args.mode == 'train':
        # Load and prepare dataset
        logging.info("Initializing dataset loading.")
        dataset = TextClassificationDataset(args.train_file)
        df = dataset.create_dataframe()
        logging.info(f"DataFrame created successfully with {len(df)} rows.")

        # Feature extraction
        feature_extractor = FeatureExtractor(df, feature_file=f"extracted_features_{args.data_name}.pkl")
        df = feature_extractor.extract_features_bulk()

        # Train and tune classical models
        classical_trainer = ClassicalModelTrainer(df, hyperparams_file="hyperparameters.json")
        classical_trainer.prepare_data()
        classical_trainer.train_models()
        classical_trainer.tune_all_models()

    elif args.mode == 'predict':
        # Batch prediction
        input_file = args.input_file
        model_filename = args.model
        output_file = args.output_file

        # Build the path for any existing feature file:
        # e.g. if input_file == "samples.json", then feature_file == "samples.json_feature.pkl"
        base_name, ext = os.path.splitext(input_file)
        existing_feature_file = f"{base_name}{ext}_feature.pkl"
        existing_feature_file = existing_feature_file.replace('.json','')

        # Load input data (list of strings)
        logging.info(f"Loading input data from {input_file}")
        try:
            with open(input_file, 'r') as f:
                texts = json.load(f)
            # Flatten if the JSON could have nested lists
            if isinstance(texts[0], list):
                texts = [item for sublist in texts for item in sublist]
            if not isinstance(texts, list):
                logging.error("Input JSON file must contain a list of strings.")
                raise ValueError("Input JSON file must contain a list of strings.")
        except Exception as e:
            logging.error("Failed to load input JSON file: %s", str(e))
            raise

        # Initialize ClassicalModelTrainer without a DataFrame (since we're predicting)
        classical_trainer = ClassicalModelTrainer(df=None, hyperparams_file="hyperparameters.json")

        # Load the saved model
        logging.info(f"Loading model {model_filename}")
        try:
            model = classical_trainer.model_manager.load_model(model_filename)
        except Exception as e:
            logging.error("Failed to load model %s: %s", model_filename, str(e))
            raise

        # Perform batch prediction (loading or extracting features as needed)
        classical_trainer.predict_texts(
            model,
            texts,
            output_file,
            existing_feature_file=existing_feature_file
        )

    else:
        logging.error("No valid mode selected. Use 'train' or 'predict'.")
        parser.print_help()


if __name__ == "__main__":
    parser = ArgumentParser(description="Text Classification Training and Prediction Script")
    subparsers = parser.add_subparsers(dest='mode', help='Mode of operation')

    # Subparser for training
    train_parser = subparsers.add_parser('train', help='Train models')
    train_parser.add_argument("--data_name", type=str, default='HC3', help="Dataset label used in output/cache file names")
    train_parser.add_argument("--train_file", type=str, default='data/detector/HC3.jsonl',
                              help="Training JSONL file with question, human_answers, and chatgpt_answers fields")

    # Subparser for prediction
    predict_parser = subparsers.add_parser('predict', help='Batch predict using a saved model')
    predict_parser.add_argument("--input_file", type=str, required=True,
                                help="Path to input JSON file containing list of strings")
    predict_parser.add_argument("--model", type=str, required=True,
                                help="Model filename to use for prediction (e.g., LogisticRegression.pkl)")
    predict_parser.add_argument("--output_file", type=str, required=True,
                                help="Path to save prediction results (e.g., predictions.csv)")

    args = parser.parse_args()

    # Set up logging configuration
    if args.mode == 'train':
        log_filename = f'ml_model_training_{args.data_name}.log'
    elif args.mode == 'predict':
        log_filename = 'ml_model_prediction.log'
    else:
        log_filename = 'ml_model.log'

    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(log_filename)
        ]
    )

    main(args)
