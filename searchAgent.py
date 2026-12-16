import asyncio
import os

from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.common_tools.tavily import tavily_search_tool

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
tavily_api_key = os.getenv("TAVILY_API_KEY")

if not groq_api_key or not tavily_api_key:
    raise ValueError("Add GROQ_API_KEY and TAVILY_API_KEY to the .env file.")

agent = Agent(
    "groq:openai/gpt-oss-120b",
    tools=[tavily_search_tool(tavily_api_key)],
    system_prompt="Search the web for the user's question and summarize the useful results clearly.",
)


async def main():
    question = input("What do you want to search? ").strip()

    if not question:
        print("Please enter a question.")
        return

    result = await agent.run(question)
    print("\nAnswer:\n")
    print(result.output)


if __name__ == "__main__":
    asyncio.run(main())