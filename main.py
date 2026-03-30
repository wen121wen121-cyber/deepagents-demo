from dotenv import load_dotenv
load_dotenv()

from deepagents import create_deep_agent
from langchain_openai import ChatOpenAI

model = ChatOpenAI(model="gpt-5.4")

def get_weather(city: str) -> str:
    """获取城市天气"""
    return f"{city}今天晴，25°C"

agent = create_deep_agent(
    model=model,
    tools=[get_weather],
    system_prompt="你是一个有用的助手",
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "北京天气怎么样"}]}
)
print(result)
