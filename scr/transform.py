# src/transform.py
from pathlib import Path
import polars as pl
import re


PROJECT_DIR = Path(__file__).resolve().parents[1]   # <- Absolute path generator
STAGING_DIR =  PROJECT_DIR /'data'/'staging'
PROCESSED_DIR = PROJECT_DIR /"data"/ "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

#Remove unwanted characters an standardize the names
def normalize_columns (columns: list[str]) -> list[str]:

    new_columns = []

    for col in columns:
        col = col.strip().lower()
        col = re.sub(r"[^\w\s]", "", col)  # remove non alphanumeric characters
        col = re.sub(r"\s+", "_", col)  #substitute double spaces with underscore
        new_columns.append(col)

    return new_columns

#Gives unique names to columns in case there is duplicate names
def unique_names(names: list[str]) -> list[str]:

    seen = {}
    out = []

    for name in names:
        if name not in seen:
            seen[name] = 0
            out.append(name)
        else:
            seen[name] += 1
            new_name = f"{name}_{seen[name]}"

            while new_name in seen:
                seen[name] += 1
                new_name = f"{name}_{seen[name]}"
            seen[new_name] = 0
            out.append(new_name)
    return out

def enforce_schema(df: pl.DataFrame) -> pl.DataFrame:
    if "plus_minus" in df.columns:
        df = df.with_columns(pl.col("plus_minus").cast(pl.Int64, strict=False))
    return df

def add_player_and_competition(df: pl.DataFrame, player_name: str, competition: str) -> pl.DataFrame:
    return df.with_columns([
        pl.lit(player_name).alias('player'),
        pl.lit(competition).alias('competition'),
    ])

def process_tables(path: Path, player_name: str, competition: str,) -> pl.DataFrame:
    df = pl.read_parquet(path)
    orig_cols = df.columns
    normalized = normalize_columns(orig_cols)
    normalized_unique = unique_names(normalized)

    #Mapping of the columns to replace them
    rename_map = {orig:new for orig, new in zip(orig_cols,normalized_unique)}

    df = df.rename(rename_map)
    df = enforce_schema(df)

    return add_player_and_competition(df, player_name,competition)

def main():

    #Read the parquet for both players
    jordan_career = STAGING_DIR / "jordan_career.parquet"
    lebron_career = STAGING_DIR / "lebron_career.parquet"
    jordan_playoffs = STAGING_DIR / "jordan_playoffs.parquet"
    lebron_playoffs  = STAGING_DIR / "lebron_playoffs.parquet"

    files = [
        (jordan_career, 'Michael Jordan', 'career'),
        (jordan_playoffs, 'Michael Jordan', 'playoffs'),
        (lebron_career, 'LeBron James', 'career'),
        (lebron_playoffs, 'LeBron James', 'playoffs')
    ]

    processed_careers_df = []
    processed_playoffs_df = []

    for path, name, competition in files:
        if not path.exists():
            print(f"No tables to process in:{path}")
            continue
        if competition == 'career':
            processed_careers_df.append(process_tables(path,name,competition))
        elif competition == 'playoffs':
            processed_playoffs_df.append(process_tables(path,name,competition))

    if not (processed_careers_df or processed_playoffs_df):
        print(f"[ERROR] No tables processed")

    if processed_careers_df:
        all_careers = pl.concat(processed_careers_df, how='vertical')
    else:
        all_careers = pl.DataFrame()

    if processed_playoffs_df:
        all_playoffs = pl.concat(processed_playoffs_df, how='vertical')
    else:
        all_playoffs = pl.DataFrame()

    #Keys for the unique method
    keys = ['date', 'player', 'competition']

    try:
        all_playoffs = all_playoffs.unique(subset=keys)
        all_careers = all_careers.unique(subset=keys)
        print(f"Deduped tables")
    except Exception as e:
        print(f"Deduping by keys failed. {e}")

    #Save of the final parquet
    out_path_careers =  PROCESSED_DIR / "michael_lebron_career.parquet"
    out_path_playoffs = PROCESSED_DIR / "michael_lebron_playoffs.parquet"
    all_playoffs.write_parquet(out_path_playoffs)
    all_careers.write_parquet(out_path_careers)
    print(f"Saved processed parquet: {out_path_playoffs} shape={all_playoffs.shape}, {out_path_careers} shape={all_careers.shape}")

if __name__ == "__main__":
    main()

