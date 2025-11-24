from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
import os

Session = scoped_session(sessionmaker())

def get_engine(settings_or_dict=None):
    # settings_or_dict can be pyramid settings mapping or dict with 'sqlalchemy.url'
    db_url = None
    if settings_or_dict:
        db_url = settings_or_dict.get('sqlalchemy.url') if isinstance(settings_or_dict, dict) else None
    if not db_url:
        db_url = os.environ.get('DATABASE_URL', 'sqlite:///dev.db')
    engine = create_engine(db_url, echo=False, future=True)
    Session.configure(bind=engine)
    return engine

def get_session():
    return Session()
