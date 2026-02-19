import pandas as pd
from typing import List, Dict, Union

class PrivacyMetrics:
    def __init__(self):
        pass

    def calculate_k_anonymity(self, df: pd.DataFrame, quasi_identifiers: List[str]) -> int:
        """
        Returns the k-value for the dataset.
        k = minimum size of any equivalence class.
        """
        if not quasi_identifiers:
            return len(df)
            
        grouped = df.groupby(quasi_identifiers).size()
        return int(grouped.min())

    def calculate_l_diversity(self, df: pd.DataFrame, quasi_identifiers: List[str], sensitive_attribute: str) -> int:
        """
        Returns the l-value for the dataset.
        l = minimum number of distinct sensitive values in any equivalence class.
        """
        if not quasi_identifiers or not sensitive_attribute:
            return 0
            
        grouped = df.groupby(quasi_identifiers)[sensitive_attribute].nunique()
        return int(grouped.min())

    def calculate_t_closeness(self, df: pd.DataFrame, quasi_identifiers: List[str], sensitive_attribute: str) -> float:
        """
        Returns the t-value (maximum distance between group distribution and global distribution).
        Simplified implementation using Total Variation Distance (TVD) for categorical sensitive attributes.
        """
        if not quasi_identifiers or not sensitive_attribute:
            return 0.0

        global_dist = df[sensitive_attribute].value_counts(normalize=True)
        groups = df.groupby(quasi_identifiers)
        
        max_t = 0.0
        
        for name, group in groups:
            group_dist = group[sensitive_attribute].value_counts(normalize=True)
            
            # Calculate TVD
            tvd = 0.5 * sum(abs(global_dist.get(val, 0) - group_dist.get(val, 0)) for val in set(global_dist.index) | set(group_dist.index))
            
            if tvd > max_t:
                max_t = tvd
                
        return float(max_t)
