from kia.db import get_connection


class KiaPipeline:

    def open_spider(self, spider):

        self.connection = get_connection()
        self.cursor = self.connection.cursor()

    def process_item(self, item, spider):

        if isinstance(item, dict) and "url" in item:

            query = """
                INSERT INTO state_city_urls
                (
                    state_name,
                    city_name,
                    url,
                    status
                )
                VALUES (%s, %s, %s, %s)
            """

            values = (
                item["state_name"],
                item["city_name"],
                item["url"],
                item["status"]
            )

            self.cursor.execute(query, values)

        elif isinstance(item, dict) and "dealer_name" in item:

            query = """
    INSERT INTO dealers
    (
        website,
        dealer_name,
        address,
        phone1,
        phone2,
        email,
        city_name,
        city_code,
        state_name,
        state_code,
        dealer_type,
        dealer_code,
        sort_id
    )
    VALUES
    (
        %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s,
        %s, %s, %s
    )
"""

            values = (
                item["website"],
                item["dealer_name"],
                item["address"],
                item["phone1"],
                item["phone2"],
                item["email"],
                item["city_name"],
                item["city_code"],
                item["state_name"],
                item["state_code"],
                item["dealer_type"],
                item["dealer_code"],
                item["sort_id"]
            )

            self.cursor.execute(query, values)

            self.connection.commit()

        return item

    def close_spider(self, spider):

        self.cursor.close()
        self.connection.close()