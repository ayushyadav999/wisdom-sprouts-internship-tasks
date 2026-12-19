import re
import sys
import pandas as pd


def main():
    input_file = sys.argv[1] if len(sys.argv) > 1 else "input.csv"
    output_file = "engineered_dataset.csv"

    df = pd.read_csv(input_file)

    required_columns = [
        "political_leader",
        "country_long",
        "continent",
        "military_rank",
        "city",
        "currency"
    ]

    missing_columns = [column for column in required_columns if column not in df.columns]
    if missing_columns:
        raise ValueError("Missing required columns: " + ", ".join(missing_columns))

    # 1. Extract only the first name of each political leader into a column named leader_first_name.
    df["leader_first_name"] = (
        df["political_leader"]
        .astype("string")
        .str.strip()
        .str.split()
        .str[0]
    )

    # 2. Extract the four-digit year from political_leader into power_start_year. Preserve missing values safely.
    extracted_year = (
        df["political_leader"]
        .astype("string")
        .str.extract(r"(\d{4})", expand=False)
    )
    df["power_start_year"] = pd.to_numeric(extracted_year, errors="coerce").astype("Int64")

    # 3. Calculate years_in_power using 2026.
    df["years_in_power"] = 2026 - df["power_start_year"]

    # 4. Create leader_experience with Beginner (under 5 years), Intermediate (5–10 years), and Experienced (above 10 years). Handle missing values.
    df["leader_experience"] = "Unknown"
    df.loc[df["years_in_power"] < 5, "leader_experience"] = "Beginner"
    df.loc[df["years_in_power"].between(5, 10), "leader_experience"] = "Intermediate"
    df.loc[df["years_in_power"] > 10, "leader_experience"] = "Experienced"

    # 5. Display all billionaire records where country_long is India.
    india_billionaires = df[df["country_long"].astype("string").str.strip().str.casefold() == "india"]
    print("\n5. Billionaire records from India:")
    print(india_billionaires.to_string(index=False))

    # 6. Count billionaire records in each continent.
    print("\n6. Billionaire records in each continent:")
    print(df["continent"].value_counts(dropna=False).to_string())

    # 7. Find the top 5 countries by billionaire record count.
    print("\n7. Top 5 countries by billionaire record count:")
    print(df["country_long"].value_counts().head(5).to_string())

    # 8. Create is_top_10_military with 1 for military rank 1–10 and 0 otherwise. Decide how you will treat missing ranks.
    military_rank = pd.to_numeric(df["military_rank"], errors="coerce")
    df["is_top_10_military"] = military_rank.between(1, 10, inclusive="both").fillna(False).astype(int)

    # 9. Find leaders whose current tenure started after 2020.
    leaders_after_2020 = df[df["power_start_year"] > 2020]
    print("\n9. Leaders whose current tenure started after 2020:")
    print(leaders_after_2020.to_string(index=False))

    # 10. Find the continent with the lowest average military rank.
    average_rank_by_continent = (
        df.assign(military_rank_numeric=military_rank)
        .groupby("continent")["military_rank_numeric"]
        .mean()
        .dropna()
    )
    print("\n10. Continent with the lowest average military rank:")
    if not average_rank_by_continent.empty:
        lowest_continent = average_rank_by_continent.idxmin()
        print(lowest_continent, average_rank_by_continent.loc[lowest_continent])
    else:
        print("No valid military rank values are available.")

    # 11. Create city_country by joining city and country_long with a comma and space.
    df["city_country"] = (
        df["city"].fillna("").astype(str).str.strip()
        + ", "
        + df["country_long"].fillna("").astype(str).str.strip()
    ).str.strip(", ")

    # 12. Count the number of unique political leader names.
    unique_leaders = df["political_leader"].nunique(dropna=True)
    print("\n12. Number of unique political leader names:")
    print(unique_leaders)

    # 13. Display all records where currency is USD, ignoring case differences.
    usd_records = df[df["currency"].astype("string").str.strip().str.casefold() == "usd"]
    print("\n13. Records where currency is USD:")
    print(usd_records.to_string(index=False))

    # 14. Create leader_tenure_group with Short (under 5), Medium (5–10), Long (above 10), and Unknown for missing.
    df["leader_tenure_group"] = "Unknown"
    df.loc[df["years_in_power"] < 5, "leader_tenure_group"] = "Short"
    df.loc[df["years_in_power"].between(5, 10), "leader_tenure_group"] = "Medium"
    df.loc[df["years_in_power"] > 10, "leader_tenure_group"] = "Long"

    # 15. Export the final engineered dataset to a new CSV file without the DataFrame index.
    df.to_csv(output_file, index=False)
    print(f"\n15. Final dataset saved as {output_file}")


if __name__ == "__main__":
    main()
