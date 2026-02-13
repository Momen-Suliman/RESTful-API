'''
CS 3700 - Networking & Distributed Computing - Fall 2025
Instructor: Thyago Mota
Student(s):
Description: Project 02 - Incidents WS (models)
'''

from sqlalchemy import Column, Integer, String, Date
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()
metadata = Base.metadata

class Key(Base):
    __tablename__ = 'keys'
    key = Column(String(32), primary_key=True)

# TODO #2: complete the definition of the Incident's model class
class Incident(Base):
    __tablename__ = 'incidents'
    slug = Column(String, primary_key=True)
    event_date = Column(Date)
    year = Column(Integer)
    month = Column(Integer)
    actor = Column(String)
    actor_type = Column(String)
    organization = Column(String)
    industry_code = Column(Integer)
    industry = Column(String)
    motive = Column(String)
    event_type = Column(String)
    event_subtype = Column(String)
    description = Column(String)
    source_url = Column(String)
    country = Column(String)
    actor_country = Column(String)

    def as_dict(self):
        return { 
            'slug': self.slug,
            'event_date': str(self.event_date),
            'year': self.year,
            'month': self.month,
            'actor': self.actor,
            'actor_type': self.actor_type,
            'organization': self.organization,
            'industry_code': self.industry_code,
            'industry': self.industry,
            'motive': self.motive,
            'event_type': self.event_type,
            'event_subtype': self.event_subtype,
            'description': self.description,
            'source_url': self.source_url,
            'country': self.country,
            'actor_country': self.actor_country
        }
