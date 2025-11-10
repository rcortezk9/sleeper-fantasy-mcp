# Sleeper Fantasy Football MCP Server

A Model Context Protocol (MCP) server for Sleeper Fantasy Football that provides AI-powered fantasy football analysis and management tools.

## Features

### 🏈 Roster Management
- View your current roster with starters and bench players
- Get AI-powered optimal lineup recommendations
- Check available roster spots

### 📊 Player Analysis
- Get player statistics and performance data
- View trending players (adds/drops)
- Search for players by name or position
- Access player projections

### 🔄 Trade Analysis
- Analyze proposed trades with AI insights
- Get trade target suggestions based on your needs
- Compare players side-by-side

### 🏥 Injury Intelligence
- Current injury report for your roster
- Historical injury risk assessment
- Find handcuff/backup players

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/sleeper-fantasy-mcp.git
cd sleeper-fantasy-mcp
```

2. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Linux/Mac
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Configuration

Add to your Claude Desktop config (`~/.config/Claude/claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "sleeper-fantasy": {
      "command": "/home/YOUR_USERNAME/Documents/sleeper-fantasy-mcp/venv/bin/python",
      "args": ["/home/YOUR_USERNAME/Documents/sleeper-fantasy-mcp/src/server.py"]
    }
  }
}
```

## Usage

Once configured in Claude Desktop, you can ask questions like:

- "Show me my current roster"
- "Who should I start this week?"
- "Should I accept this trade?"
- "Find me some good waiver wire pickups"
- "Which players have injury risk on my team?"

## Development

Built with:
- Python 3.8+
- [MCP SDK](https://github.com/modelcontextprotocol/python-sdk)
- [sleeper-api-wrapper](https://github.com/dtsong/sleeper-api-wrapper)

## API Rate Limits

Sleeper API allows up to 1000 calls per minute. This server implements basic rate limiting to stay within these limits.

## License

MIT

## Contributing

Contributions welcome! Please feel free to submit a Pull Request.

## Author

Rene Cortez

---

Built for use with [Claude Desktop](https://claude.ai/download)
