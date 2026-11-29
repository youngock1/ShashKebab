from sqlalchemy import (
	create_engine,
	Column,
	Integer,
	String,
	Text
)
from sqlalchemy.orm import declarative_base
from typing import List, Tuple, Optional, Dict
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine


# Initilization class "declarative_base"
Base = declarative_base()


# Create model cafe_info
class Cafe(Base):

	__tablename__ = 'cafe_info'

	id = Column(Integer, primary_key=True)
	phone_number = Column(String(32), nullable=True, default='+7 (951)644-44-47')
	vk = Column(String(128), nullable=True, default='-')
	geo = Column(Text, nullable=True, default='Росиия, г. Волхов, ул. Молодёжная, 12 А')
	hours = Column(String(32), nullable=True, default='09:00-20:00')
	policy = Column(Text, nullable=True, default='All is good! :)')
	philosophy = Column(Text, nullable=True, default='All is good! :)')

	def to_dict(self) -> Dict:
		return {
			'phone_number': self.phone_number,
			'vk': self.vk,
			'geo': self.geo,
			'hours': self.hours,
			'policy': self.policy,
			'philosophy': self.philosophy
	}


# Create model products
class Products(Base):

	__tablename__ = 'products'

	id = Column(Integer, primary_key=True, nullable=False)
	name = Column(Text, nullable=False)
	description = Column(Text, nullable=True)
	price = Column(Integer, nullable=False)
	weight = Column(Integer, nullable=True)

	def to_dict(self) -> Dict:
		return {
			'name': self.name,
			'description': self.description,
			'price': self.price,
			'weight': self.weight
	}

db_path = 'sqlite:///data/database.db'
engine = create_engine(db_path, echo=False,
                           connect_args={'check_same_thread': False})

Base.metadata.create_all(engine)
