import os
import logging
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models.band_model import Base
from dotenv import load_dotenv

logging.basicConfig(level=logging.INFO)

# Cargar variables de entorno desde .env
load_dotenv()

# URI para SQLite
SQLITE_URI = 'sqlite:///territorio.db'

def get_engine():
    """ Crea una conexión con la base de datos SQLite local. """
    engine = create_engine(SQLITE_URI, echo=True)
    logging.info('Conexión a SQLite exitosa.')
    return engine

engine = get_engine()
Session = sessionmaker(bind=engine)
Base.metadata.create_all(engine)

def get_db_session():
    """ Retorna una nueva sesión de base de datos para ser utilizada en los servicios o controladores. """
    return Session()