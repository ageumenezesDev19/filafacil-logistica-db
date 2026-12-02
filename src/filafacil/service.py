from .models import Coleta, PriorityEnum
from .repository import save_coleta


class RegisterError(Exception):
    pass


def cadastrar_coleta(
    customer_name: str, address: str, packages_q: int, priority: PriorityEnum
) -> Coleta:

    new_c_name = customer_name.strip()
    new_address = address.strip()

    if len(new_c_name) > 50:
        raise RegisterError(
            "Client name must have lesser then or equal to 50 characters"
        )

    if len(new_address) > 100:
        raise RegisterError("Address must have lesser then or equal to 100 characters")

    if not new_c_name:
        raise RegisterError("Customer name cannot be empty")

    if not new_address:
        raise RegisterError("Address cannot be empty")

    if packages_q <= 0:
        raise RegisterError("Packages quantity cannot be lesser or equal to zero")

    coleta_organization = {
        "customer_name": new_c_name,
        "address": new_address,
        "packages": packages_q,
        "priority": priority,
    }

    return save_coleta(coleta_organization)


def listar_coletas():
    print("Função listar_coleta() em breve")


def filtrar_coleta():
    print("Função filtrar_coleta() em breve")


def atualizar_status():
    print("Função atualizar_status() em breve")


def remover_coleta():
    print("Função remover_coleta() em breve")
