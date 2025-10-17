from sqlalchemy import Column, Integer, String
# Import the shared Base defined in band_model to avoid multiple declarative_base instances
from .band_model import Base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship


class Municipio(Base):
    __tablename__ = 'municipios'
    id = Column(Integer, primary_key=True, index=True)
    municipio = Column(String(255), nullable=False)
    descripcion = Column(String(255), nullable=False)
    departamento_id = Column(Integer, ForeignKey('departamentos.id'))
    departamento = relationship('Departamento', back_populates='municipios')


class Departamento(Base):
    __tablename__ = 'departamentos'
    id = Column(Integer, primary_key=True, index=True)
    departamento = Column(String(255), nullable=False)
    municipios = relationship('Municipio', back_populates='departamento', cascade='all, delete-orphan')
