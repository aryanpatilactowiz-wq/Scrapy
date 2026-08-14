# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class KiaStateCityItem(scrapy.Item):

    state_name = scrapy.Field()
    city_name = scrapy.Field()
    url = scrapy.Field()
    status = scrapy.Field()


class KiaDealerItem(scrapy.Item):

    website = scrapy.Field()
    dealer_name = scrapy.Field()
    address = scrapy.Field()

    phone1 = scrapy.Field()
    phone2 = scrapy.Field()
    email = scrapy.Field()

    city_name = scrapy.Field()
    city_code = scrapy.Field()

    state_name = scrapy.Field()
    state_code = scrapy.Field()

    dealer_type = scrapy.Field()
    dealer_code = scrapy.Field()

    sort_id = scrapy.Field()