from .database import SessionLocal
from .models import Coleta


def save_coleta(cadastrar_dados: dict) -> Coleta:
    with SessionLocal() as session:
        coleta = Coleta(**cadastrar_dados)
        session.add(coleta)
        session.commit()
    return coleta
