from sqlalchemy import Column, Integer, String, Enum
import enum
from database import Base

class RoleEnum(str, enum.Enum):
    estudiante = "estudiante"
    docente = "docente"
    bibliotecario = "bibliotecario"
    admin = "admin"

class UserStatus(str, enum.Enum):
    activo = "activo"
    bloqueado = "bloqueado"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    role = Column(Enum(RoleEnum), default=RoleEnum.estudiante, nullable=False)
    status = Column(Enum(UserStatus), default=UserStatus.activo, nullable=False)
