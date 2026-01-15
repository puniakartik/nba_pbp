import pandas as pd
from . import api_client
from .config import (
    TEAMS_PATH,
    PLAYERS_PATH,
    SEASONS_PATH,
    PLAYER_SEASONS_PATH,
    TEAM_SEASONS_PATH
)
from .io_utils import save_df_csv, load_df_csv


def main():
    update_players()


def update_teams():
    """Fetch and save the latest teams data from nba_api."""
    df = pd.DataFrame(api_client.fetch_raw_teams())
    save_df_csv(df, TEAMS_PATH)

def update_players():
    """Fetch and save the latest players data from nba_api."""
    df = pd.DataFrame(api_client.fetch_raw_players())
    save_df_csv(df, PLAYERS_PATH)


if __name__ == '__main__':
    main()