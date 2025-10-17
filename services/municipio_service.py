from repositories.municipio_repository import MunicipioRepository
from sqlalchemy.orm import Session


class MunicipioService:
    def __init__(self, db_session: Session):
        self.repository = MunicipioRepository(db_session)

    def listar_municipios(self):
        return self.repository.get_all_municipios()

    def obtener_municipio(self, municipio_id: int):
        return self.repository.get_municipio_by_id(municipio_id)

    def crear_municipio(self, municipio: str, descripcion: str, departamento_id: int = None):
        return self.repository.create_municipio(municipio, descripcion, departamento_id)

    def actualizar_municipio(self, municipio_id: int, municipio: str = None, descripcion: str = None, departamento_id: int = None):
        return self.repository.update_municipio(municipio_id, municipio, descripcion, departamento_id)

    def eliminar_municipio(self, municipio_id: int):
        return self.repository.delete_municipio(municipio_id)
