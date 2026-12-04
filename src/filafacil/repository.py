from sqlalchemy import select

from .database import SessionLocal
from .models import Coleta


def save_coleta(cadastrar_dados: dict) -> Coleta:
    with SessionLocal() as session:
        coleta = Coleta(**cadastrar_dados)
        session.add(coleta)
        session.commit()
    return coleta


def get_coletas() -> list[Coleta]:
    with SessionLocal() as session:
        coletas = select(Coleta).order_by(Coleta.created_at)
        query = session.execute(coletas).scalars().all()
    return query


def get_coleta_by_name(name: str) -> Coleta | None:
    with SessionLocal() as session:
        coleta = (
            select(Coleta)
            .where(Coleta.customer_name.icontains(name))
            .order_by(Coleta.created_at)
        )
        customer_name = session.execute(coleta).scalars().all()
    return customer_name


def get_coleta_by_priority(priority: str) -> Coleta | None:
    with SessionLocal() as session:
        coleta = (
            select(Coleta)
            .where(Coleta.priority == priority)
            .order_by(Coleta.created_at)
        )
        priority = session.execute(coleta).scalars().all()
    return priority


def get_coleta_by_status(status: str) -> Coleta | None:
    with SessionLocal() as session:
        coleta = (
            select(Coleta).where(Coleta.status == status).order_by(Coleta.created_at)
        )
        status = session.execute(coleta).scalars().all()
    return status


def find_coleta_by_id(coleta_id: int) -> Coleta | None:
    with SessionLocal() as session:
        coleta = session.get(Coleta, coleta_id)
    return coleta


def update_coleta_status(coleta_id: int, new_status: str) -> Coleta | None:
    with SessionLocal() as session:
        coleta = session.get(Coleta, coleta_id)
        if coleta:
            coleta.status = new_status
            session.commit()
    return coleta


def remove_coleta(coleta_id: int) -> bool:
    with SessionLocal() as session:
        coleta = session.get(Coleta, coleta_id)
        if coleta:
            session.delete(coleta)
            session.commit()
            return True
    return False
