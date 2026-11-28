from datetime import datetime
from enum import StrEnum

from sqlalchemy import Enum, String, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class PriorityEnum(StrEnum):
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"


class StatusEnum(StrEnum):
    PENDING = "pending"
    IN_ROUTE = "in_route"
    COLLECTED = "collected"
    CANCELED = "canceled"


class Coleta(Base):
    __tablename__ = "coletas"

    id: Mapped[int] = mapped_column(primary_key=True)
    customer_name: Mapped[str] = mapped_column(String(50))
    address: Mapped[str] = mapped_column(String(100))
    packages: Mapped[int]
    priority: Mapped[PriorityEnum] = mapped_column(
        Enum(
            PriorityEnum,
            name="priority_enum",
            values_callable=lambda x: [e.value for e in x],
        ),
        default=PriorityEnum.NORMAL,
    )
    status: Mapped[StatusEnum] = mapped_column(
        Enum(
            StatusEnum,
            name="status_enum",
            values_callable=lambda x: [e.value for e in x],
        ),
        default=StatusEnum.PENDING,
    )
    created_at: Mapped[datetime] = mapped_column(
        server_default=text("CURRENT_TIMESTAMP")
    )
