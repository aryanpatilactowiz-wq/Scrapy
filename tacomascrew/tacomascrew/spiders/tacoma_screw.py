import json
import scrapy


class TacomascrewSpider(scrapy.Spider):
    name = "tacomascrew"
    allowed_domains = ["tacomascrew.com"]
    start_urls = ["https://www.tacomascrew.com/api/v1/catalogpages"
        "?path=%2FCatalog%2Ffasteners%2Fbolts%2Fcap-screws-and-hex-bolts"
        "%2Fgrade-9%2F013-D09-1"
    ]

    def parse(self, response):
        data = response.json()
        product_title = data.get("title", "").strip()
        sku = data.get("productName", "").strip()
        product_id = data.get("productId", "").strip()
        category_id = data.get("category", {}).get("id", "").strip()

        product_url = (f"https://www.tacomascrew.com/Product/{sku}")
        
        
        product_api_url = (
            f"https://www.tacomascrew.com/api/v1/products/{product_id}"
            "?addToRecentlyViewed=true"
            "&applyPersonalization=true"
            f"&categoryId={category_id}"
            "&expand=documents,specifications,styledproducts,"
            "htmlcontent,attributes,crosssells,pricing,"
            "relatedproducts,brand"
            "&getLastPurchase=true"
            "&includeAlternateInventory=true"
            "&includeAttributes=IncludeOnProduct,NotFromCategory"
            "&replaceProducts=false"
        )

        yield scrapy.Request(
            url=product_api_url,
            callback=self.parse_product,
            meta={
                "product_title": product_title,
                "product_url": product_url,
                "sku": sku,
                "product_id": product_id,
            }
        )

    def parse_product(self, response):
        
        data = response.json()

        product = data.get("product", {})
        product_title = response.meta["product_title"]
        product_url = response.meta["product_url"]
        sku = response.meta["sku"]
        product_id = response.meta["product_id"]
        description = product.get("htmlContent", "").strip()
        image = product.get("largeImagePath", "").strip()
        availability = product.get("availability", {}).get("message", "")

        specifications = {}

        for attribute in product.get("attributeTypes", []):

            name = attribute.get("name", "").strip()
            values = []
            for value in attribute.get("attributeValues", []):

                value_display = value.get("valueDisplay", "").strip()

                if value_display:
                    values.append(
                        value_display
                    )

            if name:
                specifications[name] = ", ".join(
                    values
                )

        price_url = ("https://www.tacomascrew.com/api/v1/realtimepricing")

        payload = {
            "productPriceParameters": [
                {
                    "productId": product_id,
                    "unitOfMeasure": "EA",
                    "qtyOrdered": 1
                }
            ]
        }

        yield scrapy.Request(
            url=price_url,
            method="POST",
            headers={
                "Content-Type": "application/json"
            },
            body=json.dumps(payload),
            callback=self.parse_price,
            meta={
                "product_title": product_title,
                "product_url": product_url,
                "sku": sku,
                "product_id": product_id,
                "description": description,
                "image": image,
                "availability": availability,
                "specifications": specifications,
            }
        )

    def parse_price(self, response):
        data = response.json()
        price_results = data.get("realTimePricingResults", [])
        price = ""
        if price_results:
            price = price_results[0].get("unitRegularPrice")

        yield {
            "product_title": response.meta["product_title"],
            "product_url": response.meta["product_url"],
            "sku": response.meta["sku"],
            "product_id": response.meta["product_id"],
            "price": price,
            "description": response.meta["description"],
            "image": response.meta["image"],
            "availability": response.meta["availability"],
            "specifications": response.meta["specifications"],
        }