from dotenv import load_dotenv

load_dotenv() 

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_groq import ChatGroq


@tool
def get_weather_forecast(city: str, days: int = 3) -> list[dict]:
    """Get the weather forecast for a city for the Today"""
    weatherToday={
        "temperature": 22,
        "humidity": 65,
        "condition": "Pleasant",
    }
    return weatherToday


llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
)

agent = create_agent(
    model=llm,
    tools=[get_weather_forecast],
    system_prompt="You are a helpful weather assistant. Use the tool to answer weather questions.",
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "What's weather today in Bengaluru?"}]}
)

print(result["messages"])