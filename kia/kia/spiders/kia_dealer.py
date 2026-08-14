from urllib import response

import scrapy
from kia.db import (
    get_state_city_urls,
    update_state_city_status
)
from urllib.parse import urlparse, parse_qs

from kia.items import KiaDealerItem

dont_filter=True

class KiaDealerSpider(scrapy.Spider):

    name = "kia_dealer"

    allowed_domains = ["kia.com"]

    dealer_api = ("https://www.kia.com/api/kia2_in/""findAdealer.getDealerList.do")

    
    
    def start_requests(self):

        rows = get_state_city_urls()

        for row in rows:

            row_id = row[0]
            state_name = row[1]
            city_name = row[2]
            url = row[3]

            parsed_url = urlparse(url)
            query = parse_qs(parsed_url.query)

            state_key = query["state"][0]
            city_key = query["city"][0]

            print(
                f"PROCESSING: {state_name} {city_name} "
                f"{state_key} {city_key}"
            )

            yield scrapy.FormRequest(
                url=self.dealer_api,
                formdata={
                    "state": state_key,
                    "city": city_key,
                    "dealerType": "A"
                },
                callback=self.parse_dealers,
                meta={
                    "row_id": row_id,
                    "state_name": state_name,
                    "city_name": city_name,
                    "state_key": state_key,
                    "city_key": city_key
                },
                dont_filter=True
            )
    # def start_requests(self):

    #     rows = get_state_city_urls()

    #     for row in rows:

    #         row_id = row[0]
    #         state_name = row[1]
    #         city_name = row[2]
    #         url = row[3]    

    #         parsed_url = urlparse(url)

    #         query = parse_qs(parsed_url.query)

    #         state_key = query["state"][0]
    #         city_key = query["city"][0]

    #         yield scrapy.FormRequest(
    #             url=self.dealer_api,

    #             formdata={
    #                 "state": state_key,
    #                 "city": city_key,
    #                 "dealerType": "A"
    #             },

    #             callback=self.parse_dealers,

    #             meta={
    #                 "row_id": row_id,
    #                 "state_name": state_name,
    #                 "city_name": city_name,
    #                 "state_key": state_key,
    #                 "city_key": city_key
    #             }
    #         )

    def parse_dealers(self, response):

        data = response.json()

        dealers = data.get("data", [])

        state_name = response.meta["state_name"]
        city_name = response.meta["city_name"]

        print(
            f"{state_name} - {city_name} => "
            f"{len(dealers)} dealers"
        )

        for dealer in dealers:

            addr1 = dealer.get("address1", "").strip()
            addr2 = dealer.get("address2", "").strip()
            addr3 = dealer.get("address3", "").strip()

            address = " ".join(
                addr for addr in [addr1, addr2, addr3] if addr
            ) or "NA"

            yield {
                "website": dealer.get("website"),
                "dealer_name": dealer.get("dealerName"),
                "address": address,
                "phone1": dealer.get("phone1"),
                "phone2": dealer.get("phone2"),
                "email": dealer.get("email"),
                "city_name": dealer.get("cityName"),
                "city_code": dealer.get("cityCode"),
                "state_name": dealer.get("stateName"),
                "state_code": dealer.get("stateCode"),
                "dealer_type": dealer.get("dealerType"),
                "dealer_code": dealer.get("id"),
                "sort_id": dealer.get("sortId")
            }