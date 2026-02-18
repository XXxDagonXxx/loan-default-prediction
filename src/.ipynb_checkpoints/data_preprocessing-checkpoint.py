
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer

def load_data(path):
    return pd.read_csv(path)

def split_data(df):
    X = df.drop("Default", axis=1)
    y = df["Default"]
    
    return train_test_split(
        X, y, test_size=0.2,
        stratify=y,
        random_state=42
    )

def build_preprocessor(df):
    num_cols = df.select_dtypes(include=["int64","float64"]).columns.tolist()
    num_cols.remove("Default")

    cat_cols = df.select_dtypes(include=["object"]).columns.tolist()

    numeric_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median"))
    ])

    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ])

    return ColumnTransformer([
        ("num", numeric_pipeline, num_cols),
        ("cat", categorical_pipeline, cat_cols)
    ])
