import pandas as pd
from nba_api.stats.static import teams as teams_static
from nba_api.stats.static import players as players_static
from nba_api.stats.endpoints import playbyplayv3, shotchartdetail, leaguegamefinder, leaguedashplayerstats


def fetch_raw_teams() -> list[dict]:
    """Call nba_api to get the raw list of teams."""
    teams = teams_static.get_teams()
    return teams

def fetch_raw_players() -> list[dict]:
    """Call nba_api to get the raw list of players."""
    players = players_static.get_players()
    return players