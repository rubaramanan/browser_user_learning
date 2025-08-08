import asyncio
import os

from browser_use import Agent, BrowserConfig, Browser
from browser_use.llm import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

browser = Browser(
    config=BrowserConfig(
        chrome_instance_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    )
)


async def main():
    llm = ChatOpenAI(model="o4-mini",
                       temperature=1.0,
                       api_key=os.getenv('OPEN_API_KEY'))
    agent = Agent(
        task="Suggest me some good restaurants to eat kothu in colombo.",
        llm=llm,
        browser=browser
    )
    result = await agent.run()
    print(result.extracted_content())
    await browser.close()


asyncio.run(main())
