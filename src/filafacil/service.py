from .models import Coleta, PriorityEnum
from .repository import (
    get_coleta_by_name,
    get_coleta_by_priority,
    get_coleta_by_status,
    get_coletas,
    save_coleta,
)


class RegisterError(Exception):
    pass


class FilterValueError(Exception):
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
    return get_coletas()


def filtrar_coleta(filter_type: str, filter_value: str):
    if filter_value.strip() == "":
        raise FilterValueError("Filter value cannot be empty")

    if filter_type == "name":
        customer_name = filter_value.strip()
        return get_coleta_by_name(customer_name)

    elif filter_type == "priority":
        return get_coleta_by_priority(filter_value)

    elif filter_type == "status":
        return get_coleta_by_status(filter_value)

    else:
        raise ValueError("Invalid filter type")


def atualizar_status():
    print("Função atualizar_status() em breve")


def remover_coleta():
    print("Função remover_coleta() em breve")
