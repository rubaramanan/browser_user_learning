import asyncio
import os

from browser_use import Agent
from browser_use.llm import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()


async def main():
    agent = Agent(
        task="Suggest me some good restaurants to eat thali in colombo.",
        llm=ChatOpenAI(model="o4-mini",
                       temperature=1.0,
                       api_key=os.getenv('OPEN_API_KEY')),
    )
    result = await agent.run()
    print(result)


asyncio.run(main())
