"""
Sleeper API Client

Wrapper around sleeper-api-wrapper with additional helper methods
for the MCP server.
"""

import logging
from typing import Optional, Dict, List, Any
from sleeper_wrapper import League, User, Players

logger = logging.getLogger("sleeper-fantasy-mcp")


class SleeperClient:
    """Client for interacting with Sleeper API."""

    def __init__(self):
        self.user_id: Optional[str] = None
        self.username: Optional[str] = None
        self.league_id: Optional[str] = None
        self.league: Optional[League] = None
        self.user: Optional[User] = None
        self.players_data: Optional[Dict] = None

    def connect_user(self, username: str) -> Dict[str, Any]:
        """Connect to a Sleeper user by username."""
        try:
            self.username = username
            self.user = User(username)
            user_data = self.user.get_user()

            if not user_data:
                return {
                    "success": False,
                    "error": f"User '{username}' not found"
                }

            self.user_id = user_data.get("user_id")

            return {
                "success": True,
                "user_id": self.user_id,
                "username": user_data.get("display_name", username),
                "avatar": user_data.get("avatar")
            }

        except Exception as e:
            logger.error(f"Error connecting user: {e}")
            return {
                "success": False,
                "error": str(e)
            }

    def connect_league(self, league_id: str) -> Dict[str, Any]:
        """Connect to a Sleeper league."""
        try:
            self.league_id = league_id
            self.league = League(league_id)
            league_data = self.league.get_league()

            if not league_data:
                return {
                    "success": False,
                    "error": f"League '{league_id}' not found"
                }

            return {
                "success": True,
                "league_id": league_id,
                "name": league_data.get("name"),
                "season": league_data.get("season"),
                "status": league_data.get("status"),
                "total_rosters": league_data.get("total_rosters"),
                "settings": league_data.get("settings", {})
            }

        except Exception as e:
            logger.error(f"Error connecting to league: {e}")
            return {
                "success": False,
                "error": str(e)
            }

    def get_league_info(self) -> Dict[str, Any]:
        """Get detailed league information."""
        if not self.league:
            return {"error": "Not connected to a league"}

        try:
            league_data = self.league.get_league()
            rosters = self.league.get_rosters()
            users = self.league.get_users()

            # Calculate standings
            rosters_with_standings = sorted(
                rosters,
                key=lambda x: (
                    x.get("settings", {}).get("wins", 0),
                    x.get("settings", {}).get("fpts", 0)
                ),
                reverse=True
            )

            standings = []
            for i, roster in enumerate(rosters_with_standings, 1):
                user = next(
                    (u for u in users if u.get("user_id") == roster.get("owner_id")),
                    {}
                )
                standings.append({
                    "rank": i,
                    "team_name": user.get("display_name", "Unknown"),
                    "wins": roster.get("settings", {}).get("wins", 0),
                    "losses": roster.get("settings", {}).get("losses", 0),
                    "points_for": roster.get("settings", {}).get("fpts", 0),
                    "points_against": roster.get("settings", {}).get("fpts_against", 0)
                })

            return {
                "success": True,
                "league": {
                    "name": league_data.get("name"),
                    "season": league_data.get("season"),
                    "status": league_data.get("status"),
                    "total_rosters": league_data.get("total_rosters"),
                    "current_week": league_data.get("settings", {}).get("leg", 1),
                    "scoring_type": league_data.get("scoring_settings", {}).get("rec", 0),
                },
                "standings": standings
            }

        except Exception as e:
            logger.error(f"Error getting league info: {e}")
            return {"error": str(e)}

    def get_my_roster(self) -> Dict[str, Any]:
        """Get the connected user's roster."""
        if not self.league or not self.user_id:
            return {"error": "Not connected to league or user"}

        try:
            rosters = self.league.get_rosters()
            my_roster = next(
                (r for r in rosters if r.get("owner_id") == self.user_id),
                None
            )

            if not my_roster:
                return {"error": "Could not find your roster in this league"}

            # Get player data
            if not self.players_data:
                self.players_data = Players().get_all_players()

            starters = my_roster.get("starters", [])
            players = my_roster.get("players", [])
            bench = [p for p in players if p not in starters]

            def get_player_info(player_id):
                if not player_id or player_id == "0":
                    return {"name": "Empty", "position": ""}
                player = self.players_data.get(player_id, {})
                return {
                    "id": player_id,
                    "name": f"{player.get('first_name', '')} {player.get('last_name', '')}".strip() or player_id,
                    "position": player.get("position", ""),
                    "team": player.get("team", ""),
                    "status": player.get("status", "Active")
                }

            return {
                "success": True,
                "roster": {
                    "starters": [get_player_info(p) for p in starters],
                    "bench": [get_player_info(p) for p in bench],
                    "wins": my_roster.get("settings", {}).get("wins", 0),
                    "losses": my_roster.get("settings", {}).get("losses", 0),
                    "points_for": my_roster.get("settings", {}).get("fpts", 0)
                }
            }

        except Exception as e:
            logger.error(f"Error getting roster: {e}")
            return {"error": str(e)}

    def get_matchup(self, week: int) -> Dict[str, Any]:
        """Get matchup information for a specific week."""
        if not self.league or not self.user_id:
            return {"error": "Not connected to league or user"}

        try:
            matchups = self.league.get_matchups(week)
            rosters = self.league.get_rosters()
            users = self.league.get_users()

            my_roster = next(
                (r for r in rosters if r.get("owner_id") == self.user_id),
                None
            )

            if not my_roster:
                return {"error": "Could not find your roster"}

            my_matchup = next(
                (m for m in matchups if m.get("roster_id") == my_roster.get("roster_id")),
                None
            )

            if not my_matchup:
                return {"error": f"No matchup found for week {week}"}

            # Find opponent
            opponent_matchup = next(
                (m for m in matchups if m.get("matchup_id") == my_matchup.get("matchup_id") and m.get("roster_id") != my_roster.get("roster_id")),
                None
            )

            if not opponent_matchup:
                return {"error": "Could not find opponent"}

            opponent_roster = next(
                (r for r in rosters if r.get("roster_id") == opponent_matchup.get("roster_id")),
                {}
            )

            opponent_user = next(
                (u for u in users if u.get("user_id") == opponent_roster.get("owner_id")),
                {}
            )

            return {
                "success": True,
                "week": week,
                "your_score": my_matchup.get("points", 0),
                "opponent_score": opponent_matchup.get("points", 0),
                "opponent_name": opponent_user.get("display_name", "Unknown")
            }

        except Exception as e:
            logger.error(f"Error getting matchup: {e}")
            return {"error": str(e)}
