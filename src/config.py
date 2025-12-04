from pathlib import Path


# Filepaths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_ROOT / "data"

RAW_DIR = DATA_DIR / "raw"
RAW_PBP_DIR = RAW_DIR / "pbp"
RAW_SHOTS_DIR = RAW_DIR / "shots"
RAW_STATS_DIR = RAW_DIR / "stats"

PROCESSED_DIR = DATA_DIR / "processed"
PROC_PBP_DIR = PROCESSED_DIR / "pbp"
PROC_SHOTS_DIR = PROCESSED_DIR / "shots"
PROC_STATS_DIR = PROCESSED_DIR / "stats"
DIM_DIR = PROCESSED_DIR / "dim"
LINEUPS_DIR = PROCESSED_DIR / "lineups"

TEAMS_PATH = DIM_DIR / "teams.csv"
PLAYERS_PATH = DIM_DIR / "players.csv"
SEASONS_PATH = DIM_DIR / "seasons.csv"
PLAYER_SEASONS_PATH = DIM_DIR / "player_seasons.csv"
TEAM_SEASONS_PATH = DIM_DIR / "team_seasons.csv"

PLAYER_GAME_STATS_PATH = PROC_STATS_DIR / "player_game_stats.csv"
TEAM_GAME_STATS_PATH = PROC_STATS_DIR / "team_game_stats.csv"
PLAYER_SEASON_STATS_PATH = PROC_STATS_DIR / "player_season_stats.csv"
TEAM_SEASON_STATS_PATH = PROC_STATS_DIR / "team_season_stats.csv"

# TEAMS_PATH = DIM_DIR / "teams.parquet"
# PLAYERS_PATH = DIM_DIR / "players.parquet"
# SEASONS_PATH = DIM_DIR / "seasons.parquet"
# PLAYER_SEASONS_PATH = DIM_DIR / "player_seasons.parquet"
# TEAM_SEASONS_PATH = DIM_DIR / "team_seasons.parquet"

# PLAYER_GAME_STATS_PATH = PROC_STATS_DIR / "player_game_stats.parquet"
# TEAM_GAME_STATS_PATH = PROC_STATS_DIR / "team_game_stats.parquet"
# PLAYER_SEASON_STATS_PATH = PROC_STATS_DIR / "player_season_stats.parquet"
# TEAM_SEASON_STATS_PATH = PROC_STATS_DIR / "team_season_stats.parquet"

# Constants
DEFAULT_SEASON = "2024-25"
PERIOD_LENGTH_SECONDS = 12 * 60