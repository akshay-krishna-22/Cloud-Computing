import pandas as pd

def load_dataset(file_path):
    df = pd.read_csv(file_path)
    return df

def handle_missing_values(df):
    numeric_columns = df.select_dtypes(include="number").columns
    categorical_columns = df.select_dtypes(exclude="number").columns

    df[numeric_columns] = df[numeric_columns].fillna(
        df[numeric_columns].median()
    )

    for column in categorical_columns:
        df[column] = df[column].fillna(df[column].mode()[0])

    return df