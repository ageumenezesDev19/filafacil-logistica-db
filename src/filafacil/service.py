def cadastrar_coleta(
    costumer_name=str, address=str, packages_q=int, priority=str
) -> dict:

    try:
        name_length = len(costumer_name) <= 50
        address_length = len(address) <= 100

        if isinstance(costumer_name, (int, float, list, tuple)):
            raise TypeError(f"Only strings are accepted: {costumer_name}")

        if isinstance(address, (int, float, list, tuple)):
            raise TypeError(f"Only strings are accepted: {address}")

        if isinstance(packages_q, (str, float, list, tuple)):
            raise TypeError(f"Only integers are accepted: {packages_q}")

        if isinstance(priority, (int, float, list, tuple)):
            raise TypeError(f"Only strings are accepted: {priority}")

        coleta_organization = {
            costumer_name: name_length.strip().casefold(),
            address: address_length.strip().casefold(),
            packages_q: packages_q.strip(),
            priority: priority,
        }

        return coleta_organization

    except Exception() as err_msg:
        print(f"Error: {err_msg}")


def listar_coletas():
    print("Função listar_coleta() em breve")


def filtrar_coleta():
    print("Função filtrar_coleta() em breve")


def atualizar_status():
    print("Função atualizar_status() em breve")


def remover_coleta():
    print("Função remover_coleta() em breve")
