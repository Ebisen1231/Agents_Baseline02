from dotenv import load_dotenv
from langchain.agents import create_agent

load_dotenv()

def add(a: int, b: int) -> int:
    """2つの整数を足す。"""
    return a + b

agent = create_agent(
    model="openai:gpt-4.1",
    tools=[add],
    system_prompt="あなたは役に立つアシスタントです。必要なときはツールを使ってください。"
)

result = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": "123と456を足して。"}
        ]
    }
)

print(result["messages"][-1].content)