import re
from typing import List, Dict, Any

class SensitivityAnalyzer:
    def __init__(self):
        self.direct_identifiers = [
            r'ssn', r'social_security', r'email', r'phone', r'mobile', 
            r'credit_card', r'card_number', r'passport', r'id', r'uuid',
            r'name', r'patient_id', r'patient'
        ]
        self.quasi_identifiers = [
            r'zip', r'postal', r'age', r'gender', r'sex', r'dob', r'date_of_birth',
            r'race', r'ethnicity', r'nationality', r'country', r'city', r'salary', r'income'
        ]

    def analyze_schema(self, schema: Dict[str, Any]) -> Dict[str, str]:
        """
        Returns a dictionary mapping column names to their detected sensitivity type:
        'DIRECT_ID', 'QUASI_ID', or 'INSENSITIVE'
        """
        sensitivity_map = {}
        
        for col_name, metadata in schema.items():
            col_lower = col_name.lower()
            
            # Check Direct Identifiers
            if any(re.search(pattern, col_lower) for pattern in self.direct_identifiers):
                sensitivity_map[col_name] = 'DIRECT_ID'
                continue
                
            # Check Quasi Identifiers
            if any(re.search(pattern, col_lower) for pattern in self.quasi_identifiers):
                sensitivity_map[col_name] = 'QUASI_ID'
                continue
                
            # Default
            sensitivity_map[col_name] = 'INSENSITIVE'
            
        return sensitivity_map
