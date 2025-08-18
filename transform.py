import pandas as pd
from pathlib import Path

RAW = Path("data/raw/HappinessIndexData_raw.csv")
CLEAN = Path("data/clean/HappinessIndexData_clean.csv")

def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = [c.strip().replace(" ", "").replace("-", "").replace("/", "_") for c in df.columns]
    return df

def transform_data(raw_path: str = str(RAW), output_path: str = str(CLEAN)):
    # df = pd.read_csv(raw_path)
    # df = standardize_columns(df)
    # Basic cleaning
    # if "Title" in df.columns:
    #     df["Title"] = df["Title"].astype(str).str.strip()
    # # Coerce numeric types
    # if "Year" in df.columns:
    #     df["Year"] = pd.to_numeric(df["Year"], errors="coerce").astype("Int64")
    # if "Rating" in df.columns:
    #     df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
    # if "RuntimeMinutes" in df.columns:
    #     df["RuntimeMinutes"] = pd.to_numeric(df["RuntimeMinutes"], errors="coerce").astype("Int64")
    # if "Votes" in df.columns:
    #     df["Votes"] = pd.to_numeric(df["Votes"], errors="coerce").astype("Int64")

    df = pd.read_csv(raw_path)#reads CSV
    df = standardize_columns(df)
    # Basic cleaning
    if "Country" in df.columns:
        df["Country"] = df["Country"].astype(str).str.strip()
    if "Year" in df.columns:
        df["Year"] = pd.to_numeric(df["Year"], errors="coerce").astype("Int64")
    if "Internet Adoption Rate (% of Population)" in df.columns:
        df["Internet Adoption Rate (% of Population)"] = pd.to_numeric(df["Internet Adoption Rate (% of Population)"], errors="coerce").astype("float64")
    if "Daily Time Spent Using Internet (hrs)" in df.columns:
        df["Daily Time Spent Using Internet (hrs)"] = pd.to_numeric(df["Daily Time Spent Using Internet (hrs)"], errors="coerce").astype("float64")
    if "Social Media Users (% of Population)" in df.columns:
        df["Social Media Users (% of Population)"] = pd.to_numeric(df["Social Media Users (% of Population)"], error="coerce").astype("float64")
    if "Daily Time Social Media Use Hours" in df.columns:
        df["Daily Time Social Media Use Hours"] = pd.to_numeric(df["Daily Time Social Media Use Hours"], errors="coerce").astype("float64")
    if "Life Evaluation (3-year average)" in df.columns:
        df["Life Evaluation (3-year average)"] = pd.to_numeric(df["Life Evaluation (3-year average)"], errors="coerce").astype("float64")
    

    # Drop duplicates and null Countries
    before = len(df)
    df = df.drop_duplicates()
    df = df.dropna(subset=["Country"])
    for x in df.index:
        if df.loc[x,"Year"] != 2024:
            df.drop(x, inplace= True)#change original dataframe
    after = len(df)
    print(f"✅ Data transformed: dropped {before - after} rows; {after} rows remain")
    df.to_csv(output_path, index=False)
    print(f"💾 Cleaned data saved to {output_path}")

if __name__ == "__main__":
    transform_data()