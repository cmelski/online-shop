from dev.db.db_connect import DBConnect
from datetime import timedelta
from datetime import datetime


class DBClient:

    def __init__(self):
        self.connection = DBConnect()

    def get_products_from_search(self, product_name):
        cursor = self.connection.cursor
        cursor.execute("""
                        SELECT * FROM product;
                        """)
        reservation_dates = cursor.fetchall()

        return reservation_dates
