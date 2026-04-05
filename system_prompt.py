import asyncio
import json
import os
from typing import List

from browser_use import Agent, BrowserConfig, Browser, Controller
from browser_use.llm import ChatOpenAI
from dotenv import load_dotenv
from pydantic import BaseModel
from prompt import get_review_search_prompt

load_dotenv()

browser = Browser(
    config=BrowserConfig(
        chrome_instance_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    )
)


class Review(BaseModel):
    author: str
    review_text: str
    time_updated: str
    source: str

class Reviews(BaseModel):
    reviews: List[Review]

controller = Controller(output_model=Reviews)


async def main():
    llm = ChatOpenAI(model="o4-mini",
                     temperature=1.0,
                     api_key=os.getenv('OPEN_API_KEY'))

    promp = get_review_search_prompt('https://www.google.com/maps/place/?q=place_id:ChIJNf5ERfLx4joRaVlXl0Uk8ic',
                                         review_count=161)

    agent = Agent(
        task=promp,
        llm=llm,
        browser=browser,
        controller=controller
    )
    history = await agent.run()

    result = history.final_result()
    print(result)
    if result:
        parsed: Reviews = Reviews.model_validate_json(result)

        with open('hello.json', 'w', encoding='utf-8') as f:
            json.dump(parsed.model_dump(), f, indent=2)
    else:
        print("No Results found.")

    await browser.close()


asyncio.run(main())
