from pathlib import Path
import polars as pl

#Declare the Path fo the files to use and the save slot
PROJECT_DIR = Path(__file__).resolve().parents[1]   # <- Absolute path generator
RAW_DIR = PROJECT_DIR / "data" / "raw"
STAGING_DIR = PROJECT_DIR /'data'/'staging'
STAGING_DIR.mkdir(parents=True, exist_ok=True)
print(RAW_DIR)
print(STAGING_DIR)
#Dictionary of the files that will be use
DATA_FILES = {
    "jordan_career" : "jordan_career.csv",
    "lebron_career" : "lebron_career.csv",
    "jordan_playoffs" : "jordan_playoffs.csv",
    "lebron_playoffs": "lebron_playoffs.csv",
}

DICT_FILES = {
    "career" : "career_data_dictionary.csv",
    "playoffs" : "playoffs_data_dictionary.csv"
}

def load_csv(path: Path) -> pl.DataFrame:
    return pl.read_csv(path)

def save_parquet(df: pl.DataFrame, name: str):
    out = STAGING_DIR / f"{name}.parquet"
    df.write_parquet(out)
    print(f"Saved: {out} shape={df.shape}")

def main():

    #Upload the dictionaries to a dataframe and save to parquet
    for k, name in DICT_FILES.items():
         path = RAW_DIR / name
         if path.exists():
             df = load_csv(path)
             save_parquet(df, f"{k}_data_dictionary")
         else:
             print(f"File not found: {path}")


    #Upload data to Dataframe and save to parquet
    for k, name in DATA_FILES.items():
        path = RAW_DIR / name
        if path.exists():
            df = load_csv(path)
            # Add column for traceability
            df = df.with_columns(pl.lit(k).alias("source_file"))
            save_parquet(df, k)
        else:
            print(f"File not found:{path}")

if __name__ == "__main__":
    main()
