import pandas as pd
import io
import json
import zipfile
from datetime import datetime
from typing import Dict, Any, List

class DatasetService:
    def __init__(self):
        self.df = None
        self.schema = {}

    def load_dataset(self, file_content: bytes, filename: str) -> Dict[str, Any]:
        try:
            if filename.endswith('.csv'):
                self.df = pd.read_csv(io.BytesIO(file_content))
            elif filename.endswith('.xlsx'):
                self.df = pd.read_excel(io.BytesIO(file_content))
            # simple SQL handling can be added here if we receive a connection string or similar
            
            self._infer_schema()
            return {
                "message": "Dataset loaded successfully",
                "rows": len(self.df),
                "columns": list(self.df.columns),
                "preview": self.df.head(5).to_dict(orient='records')
            }
        except Exception as e:
            return {"error": str(e)}

    def _infer_schema(self):
        if self.df is None:
            return
        
        schema = {}
        for col in self.df.columns:
            dtype = str(self.df[col].dtype)
            schema[col] = {
                "type": dtype,
                "unique_count": int(self.df[col].nunique()),
                "sample_values": self.df[col].dropna().sample(min(5, len(self.df))).tolist()
            }
        self.schema = schema

    def get_schema(self) -> Dict[str, Any]:
        return self.schema

    def get_dataframe(self) -> pd.DataFrame:
        return self.df

    def run_optimization(self, privacy_config: Dict[str, Any]) -> Dict[str, Any]:
        if self.df is None:
            return {"error": "No dataset loaded"}
            
        from app.core.optimizer import Optimizer
        from app.core.sensitivity_analyzer import SensitivityAnalyzer
        
        # 1. Analyze Sensitivity
        analyzer = SensitivityAnalyzer()
        sensitivity_map = analyzer.analyze_schema(self.get_schema())
        
        # 2. Run Optimization
        optimizer = Optimizer()
        result = optimizer.optimize(self.df, sensitivity_map, privacy_config)
        
        # 3. Store Results for Download
        self.anonymized_df = result.get("anonymized_df")
        self.audit_report = {
            "system_version": "AQSA-ML v1.0",
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "parameters": privacy_config,
            "optimization_results": {
                "privacy_score": result["best_config"]["privacy_score"],
                "utility": result["best_config"]["utility"]
            },
            "best_level": result["best_config"]["level"]
        }
        
        # Remove DF from result before sending to frontend to save bandwidth
        result_to_return = result.copy()
        if "anonymized_df" in result_to_return:
            del result_to_return["anonymized_df"]
            
        return result_to_return

    def generate_download_package(self) -> io.BytesIO:
        if not hasattr(self, 'anonymized_df') or self.anonymized_df is None:
            raise ValueError("No anonymized data available. Run optimization first.")
            
        # Create ZIP in memory
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            # 1. Add CSV
            csv_buffer = io.StringIO()
            self.anonymized_df.to_csv(csv_buffer, index=False)
            zip_file.writestr("anonymized_data.csv", csv_buffer.getvalue())
            
            # 2. Add Audit Report
            json_str = json.dumps(self.audit_report, indent=2)
            zip_file.writestr("audit_report.json", json_str)
            
        zip_buffer.seek(0)
        return zip_buffer
