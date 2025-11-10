# Sleeper Fantasy MCP - Quick Start Guide

## ✅ Installation Complete!

Your Sleeper Fantasy MCP server has been installed and configured in Claude Desktop.

## 🚀 Getting Started

### 1. Restart Claude Desktop

**Important:** Close and restart Claude Desktop for the MCP server to load.

### 2. Find Your League ID

Your league ID is in your Sleeper league URL:
```
https://sleeper.com/leagues/1234567890
                          ^^^^^^^^^^
                          This is your league ID
```

### 3. Connect to Your League

In Claude Desktop, say:

> Connect to my Sleeper league. My username is YOUR_USERNAME and league ID is YOUR_LEAGUE_ID

### 4. Start Using It!

Once connected, try these commands:

**View Standings:**
> Show me the league standings

**Check Your Roster:**
> What's my current roster?

**See Your Matchup:**
> How am I doing this week? (or specify: week 10)

**Get Help:**
> What can you do with my Sleeper league?

## 🛠️ Available Tools

The MCP server provides these tools:

1. **connect_to_league** - Connect to your league (required first)
2. **get_league_info** - View league details and standings
3. **get_my_roster** - See your roster with starters and bench
4. **get_matchup** - Check your weekly matchup scores

## 📝 Example Conversation

```
You: Connect to my Sleeper league. Username is johnsmith, league ID is 987654321

Claude: ✅ Successfully connected to Sleeper!
        League: Fantasy Football 2025
        Season: 2025

You: Show me my roster

Claude: 🏈 Your Roster
        Record: 7-4 | Points: 1,234.5

        Starters:
        • Josh Allen (QB - BUF)
        • Christian McCaffrey (RB - SF)
        ...

You: Who am I playing this week?

Claude: 🏆 Week 12 Matchup
        You: 102.3 points
        Mike's Team: 95.7 points
        Status: Winning
```

## ❌ Troubleshooting

**MCP Server Not Loading:**
1. Check the Claude Desktop logs: `~/.config/Claude/logs/mcp.log`
2. Verify Python path: `which python3`
3. Make sure virtual environment is set up correctly

**Can't Connect to League:**
- Verify your username is correct (not your email)
- Check that the league ID is from your Sleeper URL
- Make sure the league exists and you're a member

**Tools Not Working:**
- Make sure you ran `connect_to_league` first
- Check that you're connected to the correct league
- Try reconnecting if you switched leagues

## 🔧 Development

Want to add features? The code is in:
- `src/server.py` - Main MCP server
- `src/sleeper_client.py` - Sleeper API wrapper

After making changes:
```bash
cd /home/recocortez/Documents/sleeper-fantasy-mcp
git add .
git commit -m "Your changes"
git push
```

## 📚 Next Features Coming

- ⏳ Player statistics and analysis
- ⏳ Trade evaluation
- ⏳ Injury risk assessment
- ⏳ Waiver wire recommendations
- ⏳ Optimal lineup suggestions

## 🐛 Report Issues

Found a bug? Have a suggestion?
- Create an issue on GitHub
- Or just ask Claude to help fix it!

---

**Ready to dominate your fantasy league? Restart Claude Desktop and let's go! 🏆**
