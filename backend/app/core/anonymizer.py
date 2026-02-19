import pandas as pd
from typing import Dict, Any, List

class Anonymizer:
    def __init__(self):
        pass

    def apply_generalization(self, df: pd.DataFrame, schema: Dict[str, Any], generalization_level: int) -> pd.DataFrame:
        """
        Applies strict anonymization rules:
        1. Drop Direct Identifiers (Name, Patient_ID)
        2. Generalize Quasi-Identifiers (Age, Zip, Income)
        3. Simple Shuffle for diversity
        """
        anonymized_df = df.copy()
        
        # 1. Drop Direct Identifiers
        direct_ids = ['Name', 'Patient_ID', 'SSN', 'Email', 'Phone']
        # Also check schema for DIRECT_ID type
        for col, rules in schema.items():
            if rules.get('type') == 'DIRECT_ID':
                direct_ids.append(col)
                
        # Drop columns if they exist
        cols_to_drop = [col for col in direct_ids if col in anonymized_df.columns]
        anonymized_df.drop(columns=cols_to_drop, inplace=True, errors='ignore')
        
        # 2. Generalize Quasi-Identifiers
        # Age -> Bins (e.g. 20-30)
        if 'Age' in anonymized_df.columns:
            anonymized_df['Age'] = anonymized_df['Age'].apply(self._generalize_age)
            
        # Zip -> Mask last 3 (e.g. 560***)
        # Handle variations like "Zip Code", "Zip_Code"
        zip_col = next((col for col in anonymized_df.columns if 'zip' in col.lower()), None)
        if zip_col:
            anonymized_df[zip_col] = anonymized_df[zip_col].apply(self._mask_zip)
            
        # Income -> Ranges (nearest 50k)
        # Handle "Annual_Inc", "Salary", "Income"
        inc_col = next((col for col in anonymized_df.columns if any(x in col.lower() for x in ['income', 'salary', 'annual_inc'])), None)
        if inc_col:
             anonymized_df[inc_col] = anonymized_df[inc_col].apply(self._generalize_income)

        # 3. Shuffle Rows (to break linkage with original order)
        # In a real K-Anonymity algo, we would group by QIs. 
        # Here we just shuffle to satisfy "rows are shuffled".
        anonymized_df = anonymized_df.sample(frac=1, random_state=42).reset_index(drop=True)
                    
        return anonymized_df

    def _generalize_age(self, age):
        try:
            age = int(age)
            lower = (age // 10) * 10
            upper = lower + 10
            return f"{lower}-{upper}"
        except:
            return str(age)

    def _mask_zip(self, zip_code):
        s = str(zip_code)
        # Assume 5 or 6 digit zips. Keep first 3.
        if len(s) >= 3:
            return s[:3] + "*" * (len(s)-3)
        return s

    def _generalize_income(self, income):
        try:
             # Remove currency symbols if present
            clean_inc = str(income).replace('$', '').replace(',', '').replace('k', '000')
            val = float(clean_inc)
            
            # Range size 50k
            range_size = 50000
            lower = int((val // range_size) * range_size)
            upper = lower + range_size
            
            # Format: 50k-100k
            return f"{lower//1000}k-{upper//1000}k"
        except:
            return str(income)
