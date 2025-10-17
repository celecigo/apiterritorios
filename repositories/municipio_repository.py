from models.municipio_model import Municipio
from sqlalchemy.orm import Session


class MunicipioRepository:
    def __init__(self, db_session: Session):
        self.db = db_session

    def get_all_municipios(self):
        return self.db.query(Municipio).all()

    def get_municipio_by_id(self, municipio_id: int):
        return self.db.query(Municipio).filter(Municipio.id == municipio_id).first()

    def create_municipio(self, municipio: str, descripcion: str, departamento_id: int = None):
        m = Municipio(municipio=municipio, descripcion=descripcion, departamento_id=departamento_id)
        self.db.add(m)
        self.db.commit()
        self.db.refresh(m)
        return m

    def update_municipio(self, municipio_id: int, municipio: str = None, descripcion: str = None, departamento_id: int = None):
        m = self.get_municipio_by_id(municipio_id)
        if not m:
            return None
        if municipio is not None:
            m.municipio = municipio
        if descripcion is not None:
            m.descripcion = descripcion
        if departamento_id is not None:
            m.departamento_id = departamento_id
        self.db.commit()
        self.db.refresh(m)
        return m

    def delete_municipio(self, municipio_id: int):
        m = self.get_municipio_by_id(municipio_id)
        if not m:
            return None
        self.db.delete(m)
        self.db.commit()
        return m
