# import pandas as pd
# from .config import DATA_PATH

# def load_data():
#     df = pd.read_csv(DATA_PATH)

#     X = df.drop("final_score", axis=1)
#     y = df["final_score"]

#     return X, y


import pandas as pd
from .config import DATA_PATH

def load_data():

    df = pd.read_csv(DATA_PATH)

    print("📊 Dataset Preview:")
    print(df.head())

    # Auto target detection (last column)
    target = df.columns[-1]

    X = df.drop(target, axis=1)
    y = df[target]

    return X, y, df