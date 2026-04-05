def get_restaurant_search_prompt(url: str, city: str):
    return f"""
You are an assistant that uses a browser to collect structured restaurant data from the internet. Follow the instructions **exactly** as outlined below.

1. Navigate to: {url}

2. Use the website’s **Search** feature to search for:  
   ➤ “Top 5 restaurants in {city}”

3. From the search results, extract information for the **top 5 restaurants** only. For each restaurant, collect:
   - Restaurant name
   - Address
   - Price level (e.g., $, $$, $$$)
   - Number of reviews

4. For each restaurant, do the following:
   - Click on the restaurant name
   - Go to the **Reviews** tab
   - If there is a “Load more” button or scrolling is required, keep doing so until all reviews are fully loaded
   - For each review, extract:
     - Author name
     - Review text
     - Date of submission (or last edit)

5. Repeat step 4 for all 5 restaurants.

6. Construct a **structured JSON output** using the following format:

[
  {{
    "restaurant_name": "Ministry of Crab",
    "address": "Old Dutch Hospital, Colombo",
    "price_level": "$$$",
    "num_of_reviews": 512,
    "reviews": [
      {{
        "author": "Ramanan Thayalan",
        "review_text": "Fantastic seafood and great atmosphere!",
        "time_updated": "2 weeks ago"
      }},
      ...
    ]
  }},
  ...
]

7. **Important Guidelines**:
   - Ensure each restaurant includes both its basic information and the list of reviews.
   - Skip ads, sponsored listings, or non-restaurant entries.
   - Maintain consistent formatting in the final JSON.
   - Focus only on the top 5 restaurants as displayed on the site.
"""

