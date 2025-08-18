import pandas as pd
from datetime import datetime

CLEAN = "data/clean/HappinessIndexData_clean.csv"

def dq_report(file_path: str = CLEAN):
    df = pd.read_csv(file_path)
    print("\n📊 DATA QUALITY REPORT")
    print("="*50)
    print(f"Rows: {len(df)} | Columns: {len(df.columns)}")
    print("\nMissing values per column:\n", df.isna().sum())
    print("\nDuplicate rows:", df.duplicated().sum())
    print("\nData types:\n", df.dtypes)

    # Rule-based checks
    print("\n🧪 RULE CHECKS")
    issues = {}

    if "Year" in df.columns:
        bad_years = df[(df["Year"].fillna(0) < 2024) | (df["Year"].fillna(9999) > 2024)]
        if not bad_years.empty:
            issues["YearRange"] = bad_years[["Country","Year"]].head(10)

    if "Internet Adoption Rate (% of Population)" in df.columns:
        bad_InternetAdoptionRates = df[(df["Internet Adoption Rate (% of Population)"].fillna(-1) < 0) | (df["Internet Adoption Rate (% of Population)"].fillna(11) > 10)]
        if not bad_InternetAdoptionRates.empty:
            issues["InternetAdoptionRateRange"] = bad_InternetAdoptionRates[["Country","Internet Adoption Rate (% of Population)"]].head(10)

    if "Daily Time Spent Using Internet (hrs)" in df.columns:
        bad_InternetHours = df[(df["Daily Time Spent Using Internet (hrs)"].fillna(-1) < 0)]
        if not bad_InternetHours.empty:
            issues["DailyInternetRange"] = bad_InternetHours[["Country","Daily Time Spent Using Internet (hrs)"]].head(10)

    if "Social Media Users (% of Population)" in df.columns:
        bad_SMusers = df[(df["Social Media Users (% of Population)"].fillna(-1) < 0) | (df["Social Media Users (% of Population)"].fillna(1) >= 1)]
        if not bad_SMusers.empty:
            issues["SocialMediaUsersRange"] = bad_SMusers[["Country","Social Media Users (% of Population)"]].head(10)

    if "Daily Time Social Media Use Hours" in df.columns:
        bad_SMhours = df[(df["Daily Time Social Media Use Hours"].fillna(-1) < 0)]
        if not bad_SMhours.empty:
            issues["DailySocialMediaRange"] = bad_SMhours[["Country","Daily Time Social Media Use Hours"]].head(10)

    if "Life Evaluation (3-year average)" in df.columns:
        bad_SMhours = df[(df["Life Evaluation (3-year average)"].fillna(-1) < 0) | (df["Life Evaluation (3-year average)"].fillna(11) > 10)]
        if not bad_SMhours.empty:
            issues["LifeEvalRange"] = bad_SMhours[["Country","Life Evaluation (3-year average)"]].head(10)

    if "Country" in df.columns:
        empty_countries = df[df["Country"].astype(str).str.strip().eq("")]
        if not empty_countries.empty:
            issues["EmptyCoutries"] = empty_countries.head(10)

    if issues:
        print("❗Issues found:")
        for name, sample in issues.items():
            print(f"\n- {name} (showing up to 10 rows):\n{sample}")
    else:
        print("✅ No rule violations detected.")
        

if __name__ == "__main__":
    dq_report()