"""Script sencillo para crear las tablas definidas por los modelos.

Uso:
  python scripts/create_tables.py

Este script importa el `engine` desde `config.database` y el `Base` desde `models.band_model`
y ejecuta `Base.metadata.create_all(engine)`.
"""
from config.database import engine
from models.band_model import Base


def main():
    print('Creando tablas en la base de datos...')
    Base.metadata.create_all(engine)
    print('Tablas creadas (si no existían).')


if __name__ == '__main__':
    main()
