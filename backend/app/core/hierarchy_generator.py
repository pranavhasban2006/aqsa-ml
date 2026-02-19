import pandas as pd
import numpy as np
from typing import Dict, Any, List

class HierarchyGenerator:
    def __init__(self):
        pass

    def generate_numerical_bins(self, series: pd.Series, bins: int = 5) -> List[tuple]:
        """
        Generate bins for numerical data using equal-width or quantiles.
        Returns a list of tuples (min, max).
        """
        # Quantile-based binning
        try:
            _, bin_edges = pd.qcut(series, q=bins, retbins=True, duplicates='drop')
            ranges = []
            for i in range(len(bin_edges)-1):
                ranges.append((float(bin_edges[i]), float(bin_edges[i+1])))
            return ranges
        except Exception:
            # Fallback to equal width if qcut fails (e.g., too many duplicates)
            Min, Max = series.min(), series.max()
            step = (Max - Min) / bins
            ranges = []
            for i in range(bins):
                ranges.append((Min + i*step, Min + (i+1)*step))
            return ranges

    def generate_categorical_hierarchy(self, series: pd.Series) -> Dict[str, str]:
        """
        For categorical data, generates a simple generalization map.
        In a real system, this would use semantic knowledge or external taxonomies.
        Here, we mock it by grouping less frequent items into 'Other'.
        """
        # Placeholder: Return mapping of value -> generalized_value
        # For now, map everything to '*' (suppression) as the top level
        # In a real app we'd have a tree.
        return {val: "*" for val in series.unique()}
