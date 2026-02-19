from typing import List, Dict, Any
import re

class QueryAnalyzer:
    def __init__(self):
        pass

    def analyze_query_workload(self, queries: List[str], schema_columns: List[str]) -> Dict[str, float]:
        """
        Parses a list of SQL queries and assigns weights to columns based on usage.
        Criteria:
        - WHERE clause: High weight (filtering)
        - GROUP BY: Medium weight (aggregation)
        - SELECT: Low weight (retrieval)
        """
        weights = {col: 1.0 for col in schema_columns} # Default weight
        
        for query in queries:
            query_upper = query.upper()
            
            # Simple heuristic regex parsing
            # In a real app, use sqlparse library
            
            for col in schema_columns:
                col_upper = col.upper()
                
                # Check WHERE usage
                if re.search(f"WHERE.*{col_upper}", query_upper, re.DOTALL):
                    weights[col] += 2.0
                    
                # Check GROUP BY usage
                if re.search(f"GROUP BY.*{col_upper}", query_upper, re.DOTALL):
                    weights[col] += 1.5
                    
                # Check presence in SELECT (if not *), though usually less critical for utility than filtering
                # if re.search(f"SELECT.*{col_upper}", query_upper):
                #     weights[col] += 0.5
                    
        # Normalize weights
        total_weight = sum(weights.values())
        if total_weight > 0:
            for col in weights:
                weights[col] = weights[col] / total_weight
                
        return weights
