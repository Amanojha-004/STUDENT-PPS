# utils.py
# This file contains helper functions for data preprocessing

import pandas as pd

def load_data(path):
    """
    Load CSV dataset
    """
    return pd.read_csv(path)


def split_features_target(data):
    """
    Separate input (X) and output (y)
    """
    X = data.drop("result", axis=1)
    y = data["result"]
    return X, y