from pathlib import Path
import duckdb

PROJECT_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"
DUCKDB_PATH = PROJECT_DIR / "data" / "nba.duckdb"

def test_processed_parquets_exist():
    """
    Check that the processed parquet files for careers and playoffs exist.
    """
    career = PROCESSED_DIR / "michael_lebron_career.parquet"
    playoffs = PROCESSED_DIR / "michael_lebron_playoffs.parquet"
    assert career.exists(), f"Expected processed career parquet at {career}"
    assert playoffs.exists(), f"Expected processed playoffs parquet at {playoffs}"

def test_duckdb_tables_exist():
    """
    Connect to DuckDB and assert that the expected tables exist.
    """
    assert DUCKDB_PATH.exists(), f"DuckDB file not found at {DUCKDB_PATH}"
    con = duckdb.connect(str(DUCKDB_PATH))
    try:
        res = con.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'main'
              AND table_name IN ('all_careers', 'all_playoffs')
        """).fetchall()
        found = {r[0] for r in res}
        # At least one of the expected tables should exist (depending on your pipeline)
        assert found, f"None of the expected tables found in {DUCKDB_PATH} (checked: all_careers, all_playoffs, all_stats)"
    finally:
        con.close()

