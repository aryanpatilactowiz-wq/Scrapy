import scrapy


class KiaStateCitySpider(scrapy.Spider):

    name = "kia_state_city"

    allowed_domains = ["kia.com"]

    start_urls = [
        "https://www.kia.com/api/kia2_in/findAdealer.getStateCity.do"
    ]

    def parse(self, response):

        data = response.json()

        state_city = data["data"]["stateAndCity"]

        for item in state_city:

            state_name = item["val1"]["value"]
            state_key = item["val1"]["key"]

            for city in item["val2"]:

                city_name = city["value"]
                city_key = city["key"]

                url = (
                    "https://www.kia.com/in/buy/find-a-dealer/result.html"
                    f"?state={state_key}&city={city_key}"
                )

                yield {
                    "state_name": state_name,
                    "city_name": city_name,
                    "url": url,
                    "status": "pending"
                }