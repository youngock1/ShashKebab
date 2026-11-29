from database import DatabaseManager
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import create_engine

from models import Cafe

Base = declarative_base()


#engine = create_engine('sqlite:///data/database.db', echo=False,
#                           connect_args={'check_same_thread': False})
#Base.metadata.create_all(engine)

db = DatabaseManager()



if __name__ == '__main__':
    name = str(input("NAME:\t"))
    description = str(input("DESCRIPTION:\t"))
    price = int(input("PRICE:\t"))
    weight = int(input("WEIGHT:\t"))
    data = {'name': name, 'description': description, 'price': price, 'weight': weight}
    db.create_product(data)
    print(db.get_products())