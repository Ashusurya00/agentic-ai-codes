from phi.agent import Agent, RunResponse
from phi.model.google import Gemini
from phi.tools.duckduckgo import DuckDuckGo
from dotenv import load_dotenv
import os
import json

# Load env
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise RuntimeError("❌ GEMINI_API_KEY not found. Check your .env file.")

os.environ["GOOGLE_API_KEY"] = api_key


# ------------------ MODEL ------------------
model = Gemini(id="gemini-2.5-flash")

# ------------------ LIVE MATCH AGENT ------------------
match_agent = Agent(
    name="Live Match Agent",
    model=model,
    tools=[DuckDuckGo()],
    instructions=[
        "Search for the latest India vs Australia cricket match score.",
        "Return ONLY valid JSON in this format:",
        """
        {
          "match": "",
          "score": "",
          "overs": "",
          "top_players": [
            { "name": "", "performance": "" }
          ],
          "status": ""
        }
        """
    ],
    response_type="json",
    show_tool_calls=False,
)

# ------------------ PLAYER STATS AGENT ------------------
player_agent = Agent(
    name="Player Stats Agent",
    model=model,
    tools=[DuckDuckGo()],
    instructions=[
        "Find recent performance of Abhishek Sharma in last 5 matches.",
        "Return ONLY valid JSON in this format:",
        """
        {
          "player": "Abhishek Sharma",
          "recent_matches": [
            {
              "match": "",
              "runs": "",
              "wickets": "",
              "strike_rate": ""
            }
          ]
        }
        """
    ],
    response_type="json",
    show_tool_calls=False,
)

# ------------------ CRICKET NEWS AGENT ------------------
news_agent = Agent(
    name="Cricket News Agent",
    model=model,
    tools=[DuckDuckGo()],
    instructions=[
        "Find latest cricket news.",
        "Return ONLY valid JSON in this format:",
        """
        {
          "news": [
            {
              "headline": "",
              "source": ""
            }
          ]
        }
        """
    ],
    response_type="json",
    show_tool_calls=False,
)

# ------------------ TEAM AGENT ------------------
cricket_team = Agent(
    name="Cricket Analysis Team",
    model=model,
    team=[match_agent, player_agent, news_agent],
    instructions=[
        "Combine all agent outputs into ONE JSON object.",
        "Do NOT add explanations.",
        "Final format:",
        """
        {
          "live_match": {},
          "player_performance": {},
          "latest_news": []
        }
        """
    ],
    response_type="json",
    show_tool_calls=False,
)

# ------------------ RUN ------------------
response: RunResponse = cricket_team.run(
    "Get India vs Australia score, Abhishek Sharma recent form, and latest cricket news."
)

print(json.dumps(response.content, indent=2))
