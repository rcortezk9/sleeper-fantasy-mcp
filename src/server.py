#!/usr/bin/env python3
"""
Sleeper Fantasy Football MCP Server

A Model Context Protocol server providing AI-powered fantasy football
analysis and management tools for Sleeper leagues.
"""

import asyncio
import logging
import json
from typing import Any, Sequence

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from sleeper_client import SleeperClient

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("sleeper-fantasy-mcp")

# Initialize MCP server
app = Server("sleeper-fantasy-mcp")

# Initialize Sleeper API client
client = SleeperClient()


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available MCP tools."""
    return [
        Tool(
            name="connect_to_league",
            description="Connect to your Sleeper league using your username and league ID. This must be called first before using other tools.",
            inputSchema={
                "type": "object",
                "properties": {
                    "username": {
                        "type": "string",
                        "description": "Your Sleeper username"
                    },
                    "league_id": {
                        "type": "string",
                        "description": "The league ID (found in your league URL)"
                    }
                },
                "required": ["username", "league_id"]
            }
        ),
        Tool(
            name="get_league_info",
            description="Get information about your connected league including settings, standings, and current week.",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="get_my_roster",
            description="View your current roster with starters, bench players, and their positions.",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            }
        ),
        Tool(
            name="get_matchup",
            description="Get your matchup information for a specific week.",
            inputSchema={
                "type": "object",
                "properties": {
                    "week": {
                        "type": "integer",
                        "description": "Week number (1-18)"
                    }
                },
                "required": ["week"]
            }
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> Sequence[TextContent]:
    """Handle tool calls."""

    if name == "connect_to_league":
        return await connect_to_league(arguments)
    elif name == "get_league_info":
        return await get_league_info()
    elif name == "get_my_roster":
        return await get_my_roster()
    elif name == "get_matchup":
        return await get_matchup(arguments)
    else:
        return [TextContent(
            type="text",
            text=f"Unknown tool: {name}"
        )]


async def connect_to_league(arguments: dict) -> Sequence[TextContent]:
    """Connect to a Sleeper league."""
    username = arguments.get("username")
    league_id = arguments.get("league_id")

    if not username or not league_id:
        return [TextContent(
            type="text",
            text="❌ Error: Both username and league_id are required"
        )]

    # Connect to user
    user_result = client.connect_user(username)
    if not user_result.get("success"):
        error = user_result.get("error", "Unknown error")
        return [TextContent(
            type="text",
            text=f"❌ Failed to connect user: {error}"
        )]

    # Connect to league
    league_result = client.connect_league(league_id)
    if not league_result.get("success"):
        error = league_result.get("error", "Unknown error")
        return [TextContent(
            type="text",
            text=f"❌ Failed to connect to league: {error}"
        )]

    logger.info(f"Connected to league {league_id} for user {username}")

    return [TextContent(
        type="text",
        text=f"""✅ Successfully connected to Sleeper!

**User:** {user_result.get('username')}
**League:** {league_result.get('name')}
**Season:** {league_result.get('season')}
**Status:** {league_result.get('status')}

You can now use:
• get_league_info - View league standings
• get_my_roster - See your roster
• get_matchup - Check your matchup"""
    )]


async def get_league_info() -> Sequence[TextContent]:
    """Get league information."""
    if not client.league_id:
        return [TextContent(
            type="text",
            text="❌ Please connect to a league first using connect_to_league"
        )]

    result = client.get_league_info()

    if "error" in result:
        return [TextContent(
            type="text",
            text=f"❌ Error: {result['error']}"
        )]

    league = result["league"]
    standings = result["standings"]

    # Format standings table
    standings_text = "\n".join([
        f"{s['rank']}. {s['team_name']}: {s['wins']}-{s['losses']} ({s['points_for']:.1f} PF)"
        for s in standings[:10]  # Top 10
    ])

    return [TextContent(
        type="text",
        text=f"""📊 **{league['name']}**

**Season:** {league['season']} | **Week:** {league['current_week']}
**Status:** {league['status']} | **Teams:** {league['total_rosters']}

**Standings:**
{standings_text}"""
    )]


async def get_my_roster() -> Sequence[TextContent]:
    """Get user's roster."""
    if not client.league_id:
        return [TextContent(
            type="text",
            text="❌ Please connect to a league first using connect_to_league"
        )]

    result = client.get_my_roster()

    if "error" in result:
        return [TextContent(
            type="text",
            text=f"❌ Error: {result['error']}"
        )]

    roster = result["roster"]

    # Format starters
    starters_text = "\n".join([
        f"  • {p['name']} ({p['position']} - {p['team']}) {p['status']}"
        for p in roster["starters"]
        if p['name'] != "Empty"
    ])

    # Format bench
    bench_text = "\n".join([
        f"  • {p['name']} ({p['position']} - {p['team']}) {p['status']}"
        for p in roster["bench"]
    ])

    return [TextContent(
        type="text",
        text=f"""🏈 **Your Roster**

**Record:** {roster['wins']}-{roster['losses']} | **Points:** {roster['points_for']:.1f}

**Starters:**
{starters_text}

**Bench:**
{bench_text}"""
    )]


async def get_matchup(arguments: dict) -> Sequence[TextContent]:
    """Get matchup for a specific week."""
    if not client.league_id:
        return [TextContent(
            type="text",
            text="❌ Please connect to a league first using connect_to_league"
        )]

    week = arguments.get("week")
    if not week:
        return [TextContent(
            type="text",
            text="❌ Error: Week number is required"
        )]

    result = client.get_matchup(week)

    if "error" in result:
        return [TextContent(
            type="text",
            text=f"❌ Error: {result['error']}"
        )]

    status = "Winning" if result["your_score"] > result["opponent_score"] else "Losing"
    if result["your_score"] == result["opponent_score"]:
        status = "Tied"

    return [TextContent(
        type="text",
        text=f"""🏆 **Week {result['week']} Matchup**

**You:** {result['your_score']:.1f} points
**{result['opponent_name']}:** {result['opponent_score']:.1f} points

**Status:** {status}"""
    )]


async def main():
    """Run the MCP server."""
    logger.info("Starting Sleeper Fantasy MCP Server...")

    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
