import pandas as pd
from pathlib import Path
from .config import (
    RAW_PBP_DIR,
    RAW_SHOTS_DIR,
    PROC_PBP_DIR,
    PROC_SHOTS_DIR,
    LINEUPS_DIR
)


def ensure_dir(path: Path) -> None:
    """
    Ensure that the directory for the given path exists.
    
    Args:
        path (Path): The file or directory path.

    Returns:
        None
    """
    if path.suffix:
        path.parent.mkdir(parents=True, exist_ok=True)
    else:
        path.mkdir(parents=True, exist_ok=True)


def load_df_csv(path: Path) -> pd.DataFrame:
    """Load a DataFrame from a CSV file."""
    df = pd.read_csv(path)
    return df

def save_df_csv(df: pd.DataFrame, path: Path) -> None:
    """Save a DataFrame to a CSV file."""
    ensure_dir(path)
    df.to_csv(path, index=False)

def load_df_parquet(path: Path) -> pd.DataFrame:
    """Load a DataFrame from a Parquet file."""
    df = pd.read_parquet(path)
    return df

def save_df_parquet(df: pd.DataFrame, path: Path) -> None:
    """Save a DataFrame to a Parquet file."""
    ensure_dir(path)
    df.to_parquet(path, index=False)


def raw_pbp_path(game_id: str) -> Path:
    """Path for raw PBP (PlayByPlayV3) for a single game."""
    return RAW_PBP_DIR / f"{game_id}.parquet"

def proc_pbp_path(game_id: str) -> Path:
    """Path for processed PBP events for a single game."""
    return PROC_PBP_DIR / f"{game_id}.parquet"

def raw_shots_path(game_id: str) -> Path:
    """Path for raw ShotChartDetail for a single game."""
    return RAW_SHOTS_DIR / f"{game_id}.parquet"

def proc_shots_path(game_id: str) -> Path:
    """Path for processed shot table for a single game."""
    return PROC_SHOTS_DIR / f"{game_id}.parquet"

def lineups_path(game_id: str, team_id: int | None = None) -> Path:
    """Path for lineup stints for a game (optionally split by team)."""
    if team_id is None:
        return PROC_LINEUPS_DIR / f"{game_id}.parquet"
    return PROC_LINEUPS_DIR / f"{game_id}_{team_id}.parquet"