import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, f1_score
from typing import Dict, Any

class MLEvaluator:
    def __init__(self):
        pass

    def evaluate_utility(self, original_df: pd.DataFrame, anonymized_df: pd.DataFrame, target_column: str, task_type: str = 'classification') -> Dict[str, float]:
        """
        Trains a model on both original and anonymized data and compares performance.
        Returns a dictionary of metrics.
        """
        if target_column not in original_df.columns:
            return {"error": "Target column not found"}
            
        # simple preprocessing: drop non-numeric for now or encode
        # In a real app, we'd need a robust preprocessor
        
        try:
            # Prepare data
            X_orig = original_df.drop(columns=[target_column]).select_dtypes(include=['number'])
            y_orig = original_df[target_column]
            
            X_anon = anonymized_df.drop(columns=[target_column]).select_dtypes(include=['number'])
            y_anon = anonymized_df[target_column] # Assuming target isn't anonymized/distorted too much

            # Train on Original
            acc_orig = self._train_and_score(X_orig, y_orig)
            
            # Train on Anonymized
            acc_anon = self._train_and_score(X_anon, y_anon)
            
            return {
                "original_accuracy": acc_orig,
                "anonymized_accuracy": acc_anon,
                "utility_retention": acc_anon / acc_orig if acc_orig > 0 else 0
            }
        except Exception as e:
            return {"error": str(e)}

    def _train_and_score(self, X, y):
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
        model = LogisticRegression(max_iter=200)
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        return accuracy_score(y_test, preds)
