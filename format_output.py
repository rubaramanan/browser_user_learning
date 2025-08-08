import asyncio
import os
from typing import List

from browser_use import Agent, BrowserConfig, Browser, Controller
from browser_use.llm import ChatOpenAI
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()

browser = Browser(
    config=BrowserConfig(
        chrome_instance_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    )
)


class Restaurant(BaseModel):
    place_id: str
    rating: float
    num_comments: int


class Restaurants(BaseModel):
    restaurants: List[Restaurant]


controller = Controller(output_model=Restaurants)


async def main():
    llm = ChatOpenAI(model="o4-mini",
                     temperature=1.0,
                     api_key=os.getenv('OPEN_API_KEY'))
    agent = Agent(
        task="Suggest me some good restaurants to eat kothu in colombo.",
        llm=llm,
        browser=browser,
        controller=controller
    )
    history = await agent.run()

    result = history.final_result()
    if result:
        parsed: Restaurants = Restaurants.model_validate_json(result)

        for restaurant in parsed.restaurants:
            print(f"place_id: {restaurant.place_id}")
            print(f"review_count: {restaurant.num_comments}")
    else:
        print("No Results found.")

    await browser.close()


asyncio.run(main())
