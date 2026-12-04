from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from .models import Base

engine = create_engine("sqlite:///data/coletas.db")
# To see the logs:, echo=True


def make_tables():
    data_dir = Path.cwd() / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    Base.metadata.create_all(bind=engine)


SessionLocal = sessionmaker(engine, expire_on_commit=False)
