import os
import requests
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from langchain_core.tools import tool  

load_dotenv()

# LLM
llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="openai/gpt-oss-120b"
)

# Weather Tool
@tool
def get_temperature(city: str) -> str:
    """Get the current temperature for a given city using OpenWeatherMap API."""
    api_key = os.getenv("OPENWEATHERMAP_API_KEY")
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()
    
    if response.status_code == 200:
        temp = data['main']['temp']
        return f"The current temperature in {city} is {temp}°C."
    else:
        return f"Could not retrieve weather data for {city}. Please check the city name and try again."

# Agent
tools = [get_temperature]
agent = create_react_agent(llm, tools)

# Run
query = "What is the current temperature in Mumbai?"
response = agent.invoke({"messages": [("user", query)]})
print("\nResponse from Alex:", response["messages"][-1].content)