import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
import shap
import json

class AMLRiskScorer:
    """
    ML-based anomaly detection tool for AML Risk Alerting (Scenario 3).
    Combines Scikit-Learn Isolation Forest with SHAP local explainability.
    """
    def __init__(self, contamination=0.03, random_state=42):
        self.model = IsolationForest(contamination=contamination, random_state=random_state)
        self.feature_names = ["amount_hkd", "velocity_score", "counterparty_risk_score", "structuring_indicator"]
        self.is_fitted = False

    def _extract_features(self, transactions_df):
        """Extracts numerical features from transaction records for ML modeling."""
        features = []
        for idx, row in transactions_df.iterrows():
            amount = row.get("amount_hkd", 0.0)
            # Structuring indicator: 1 if amount is between 4.8M and 5.0M HKD (just below reporting threshold)
            structuring = 1.0 if 4800000.0 <= amount <= 5000000.0 else 0.0
            
            # Counterparty offshore risk heuristic
            counterparty = str(row.get("counterparty", ""))
            cp_risk = 0.9 if "Offshore" in counterparty or "Cayman" in counterparty or "BVI" in counterparty else 0.1
            
            # Velocity heuristic based on amount magnitude
            velocity = min(amount / 1000000.0, 10.0)
            
            features.append([amount, velocity, cp_risk, structuring])
        return np.array(features)

    def fit_and_score(self, transactions_list):
        """
        Fits Isolation Forest on transaction batch and computes anomaly scores & SHAP values.
        Returns detailed JSON-compatible analysis.
        """
        df = pd.DataFrame(transactions_list)
        X = self._extract_features(df)
        
        # Fit Isolation Forest
        self.model.fit(X)
        self.is_fitted = True
        
        # Predict anomaly scores (-1 for anomalies, 1 for normal)
        predictions = self.model.predict(X)
        raw_scores = self.model.decision_function(X) # lower score = more anomalous
        
        # Compute SHAP values using KernelExplainer or TreeExplainer approximation
        # For IsolationForest, TreeExplainer or background sampler works well
        background = X[:50] if len(X) >= 50 else X
        explainer = shap.TreeExplainer(self.model, background, feature_perturbation="tree_path_dependent")
        shap_values = explainer.shap_values(X)
        
        results = []
        for i, row in df.iterrows():
            is_anomaly = bool(predictions[i] == -1)
            # Convert decision function score to a 0-100 risk score
            normalized_risk = float(max(0.0, min(100.0, (0.5 - raw_scores[i]) * 100.0)))
            
            # Extract top SHAP contributors
            row_shap = shap_values[i] if isinstance(shap_values, np.ndarray) else shap_values[0][i]
            contributions = []
            for f_idx, f_name in enumerate(self.feature_names):
                contributions.append({
                    "feature": f_name,
                    "value": float(X[i][f_idx]),
                    "shap_impact": float(row_shap[f_idx])
                })
            # Sort by absolute impact
            contributions.sort(key=lambda x: abs(x["shap_impact"]), reverse=True)
            
            results.append({
                "tx_id": row.get("tx_id", f"TX-{i}"),
                "amount_hkd": float(row.get("amount_hkd", 0.0)),
                "counterparty": row.get("counterparty", "Unknown"),
                "is_anomaly": is_anomaly,
                "risk_score": round(normalized_risk, 2),
                "top_shap_explanations": contributions[:2]
            })
            
        return {
            "total_analyzed": len(df),
            "total_anomalies_detected": int(sum(1 for r in results if r["is_anomaly"])),
            "transactions_analysis": results
        }

if __name__ == "__main__":
    # Test with sample generated data
    with open("2_data/processed/sample_aml_transactions.json", "r", encoding="utf-8") as f:
        sample_txs = json.load(f)
        
    scorer = AMLRiskScorer()
    analysis_output = scorer.fit_and_score(sample_txs[:50]) # Test first 50
    print(json.dumps(analysis_output, indent=2))
