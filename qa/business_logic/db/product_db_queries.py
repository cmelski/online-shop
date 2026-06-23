from qa.core.db.db_client import DBClient


class ProductDBQueries(DBClient):

    def __init__(self):
        super().__init__()

    def seed_products(self, products):
        cursor = self.cursor

        for product in products:
            # print(product)
            cursor.execute("""
                    INSERT INTO product
                    (product_name, product_description, product_price, status)
                    VALUES (%s, %s, %s, %s)
                """, (
                product['name'],
                product['description'],
                product['price'],
                product['status']
            ))
        self.commit()
