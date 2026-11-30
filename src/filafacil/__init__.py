from .controller import execute_menu
from .database import make_tables


def main() -> None:
    make_tables()
    execute_menu()
