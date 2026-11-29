from sqlalchemy.orm import declarative_base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from typing import List, Tuple, Optional, Dict

from models import Cafe, Products


Base = declarative_base()


# Functiion initilization database
def init_db(db_path=None):

    if db_path is None:
        db_path = 'sqlite:///data/database.db'

    if not isinstance(db_path, str):
        db_path = 'sqlite:///data/database.db'

    engine = create_engine(db_path, echo=False,
                           connect_args={'check_same_thread': False})

    Base.metadata.create_all(engine)

    return engine

# Function creating session


def get_session(engine):
    Session = sessionmaker(bind=engine)
    return Session()

class DatabaseManager:
    # Function init class
    def __init__(self, db_path=None):
        self.engine = init_db(db_path)
        self.session = get_session(self.engine)

    # Function closing session
    def __exit__(self):
        self.session.close()

    # CRUD functions with cafe info

    def seed_data(self, data: dict) -> Cafe:
        phone = data.get("phone_number")
        vk = data.get("vk")
        geo = data.get("geo")
        hours = data.get("hours")
        policy = data.get("policy")
        philosophy = data.get("philosophy")
        cafe = Cafe(phone_number=phone, vk=vk, geo=geo, hours=hours, policy=policy, philosophy=philosophy)
        self.session.add(cafe)
        self.session.commit()
        return cafe

    def get_cafe_info(self):
        cafe = self.session.query(Cafe).first()
        return cafe.to_dict() if cafe else None

    def update_cafe_info(self, **kwargs):
        cafe = self.session.query(Cafe).first()
        if cafe:
            for key, value in kwargs.items():
                if hasattr(cafe, key) and value is not None:
                    setattr(cafe, key, value)
            self.session.commit()
        return cafe.to_dict()

    def delete_cafe_info(self):
        cafe = self.session.query(Cafe).first()
        if cafe:
            self.session.delete(cafe)
            self.session.commit()
            return True
        return False

    # CRUD functions with products info

    def create_product(self, data: dict) -> Bool:
        name = data.get("name")
        description = data.get("description")
        price = data.get("price")
        weight = data.get("weight")
        product = Products(name=name, description=description, price=price, weight=weight)
        self.session.add(product)
        self.session.commit()
        return True

    def get_product(self, id: int) -> Products:
        product = self.session.query(Products).filter(
            Products.id == id).first()
        return product.to_dict() if product else None

    def get_products(self) -> List[Dict]:
        products = self.session.query(Products).all()

        return [product.to_dict() for product in products]

    def update_info_product(self, id: int, **kwargs):
        product = self.session.query(Products).filter(
            Products.id == id).first()
        if product:
            for key, value in kwargs.items():
                if hasattr(product, key) and value is not None:
                    setattr(product, key, value)
            self.session.commit()
        return product

    def delete_info_product(self, id: int) -> Bool:
        product = self.session.query(Products).filter(
            Products.id == id).first()
        if product:
            self.session.delete(product)
            self.session.commit()
            return True
        return False


if __name__ == '__main__':
    db = DatabaseManager()
    print(db.seed_data({'phone_number':'+79083028453',
              'vk': 'https://vk.com/id1332176',
              'geo': 'Russia',
              'hours': '09:00-20:00'}))