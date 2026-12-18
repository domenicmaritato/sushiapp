from sqlalchemy import Column, String, Integer, Date
from sqlalchemy.orm import declarative_base
import datetime
import os

Base = declarative_base()

class Order(Base):
    __tablename__ = "Orders"

    id = Column(Integer, primary_key=True, autoincrement=True)
    customer_name = Column(String, nullable=False)
    orders = Column(String, nullable=False)
    table_number = Column(Integer, nullable=False)
    date_created = Column(Date, nullable=False, default=datetime.datetime.now(datetime.timezone.utc))

    def toJSON(self):
        return {
            "id": self.id,
            "customer_name": self.customer_name,
            "orders": self.orders,
            "table_number": self.table_number,
            "date_created": self.date_created
        }
