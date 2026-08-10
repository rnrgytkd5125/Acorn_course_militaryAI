# Data Loader Module
# Purpose: Loads and manages data from various sources
# Functions: load_data() - loads sample data for training

def load_data():
    """
    Loads sample dataset for machine learning

    Returns:
        X: list of features
        y: list of labels/targets
    """
    X = [1, 2, 3, 4, 5, 6, 7]
    y = [45, 50, 60, 40, 65, 75, 85]
    return X, y
