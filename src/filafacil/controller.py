from .models import PriorityEnum, StatusEnum
from .service import (
    FilterValueError,
    RegisterError,
    WrongIdError,
    atualizar_status,
    cadastrar_coleta,
    filtrar_coleta,
    get_coleta_by_id,
    listar_coletas,
    remover_coleta,
)


def execute_menu():
    while True:
        print("\nMenu:")
        print("1. Cadastrar coleta")
        print("2. Listar coletas")
        print("3. Filtrar coletas")
        print("4. Atualizar status da coleta")
        print("5. Remover coleta")
        print("0. Sair")

        option = input("Escolha uma opção: ").strip()

        match option:
            # 1. Cadastrar coleta
            case "1":
                try:
                    register_name = input("Nome do cliente:  ")
                    register_address = input("Endereço:  ")
                    register_packages_quantity = int(input("Quantidade de pacotes:  "))
                    input_priority = input(
                        "Prioridade (1. baixa, 2. normal, 3. alta, Enter. normal):  "
                    ).strip()
                    register_priority = ""
                    match input_priority:
                        case "1":
                            register_priority = PriorityEnum.LOW
                        case "2":
                            register_priority = PriorityEnum.NORMAL
                        case "3":
                            register_priority = PriorityEnum.HIGH
                        case "":
                            register_priority = PriorityEnum.NORMAL
                        case _:
                            print("Opção inválida. Definindo prioridade como 'normal'.")
                            register_priority = PriorityEnum.NORMAL

                    cadastro = cadastrar_coleta(
                        register_name,
                        register_address,
                        register_packages_quantity,
                        register_priority,
                    )

                    print(f"Coleta cadastrada com sucesso! ID: {cadastro.id}")

                except ValueError:
                    print("Oops!  Valor Invalido dos Pacotes. Tente novamente...")
                except RegisterError as err:
                    print(f"Oops! {err}")

            case "2":
                # 2. Listar coletas
                list_coletas_result = listar_coletas()
                if not list_coletas_result:
                    print("Nenhuma coleta cadastrada.")
                else:
                    print("Coletas cadastradas:")
                    for coleta in list_coletas_result:
                        print(
                            f"ID: {coleta.id}, Cliente: {coleta.customer_name}, Endereço: {coleta.address}, "
                            f"Pacotes: {coleta.packages}, Prioridade: {coleta.priority.value}, "
                            f"Status: {coleta.status.value}"
                        )

            case "3":
                # 3. Filtrar coletas
                try:
                    filter_coleta = input(
                        "Filtrar por (1. Status, 2. Prioridade, 3. Nome):  "
                    ).strip()
                    match filter_coleta:
                        case "1":
                            the_status = input(
                                "Digite o status (1. Pendente, 2. Em rota, 3. Coletado, 4. Cancelado):  "
                            ).strip()
                            match the_status:
                                case "1":
                                    the_status = StatusEnum.PENDING
                                case "2":
                                    the_status = StatusEnum.IN_ROUTE
                                case "3":
                                    the_status = StatusEnum.COLLECTED
                                case "4":
                                    the_status = StatusEnum.CANCELED
                                case _:
                                    print("Opção inválida")
                                    continue
                            filtered_coletas = filtrar_coleta("status", the_status)
                            if not filtered_coletas:
                                print(
                                    "Nenhuma coleta encontrada para o status informado."
                                )
                            else:
                                for coleta in filtered_coletas:
                                    print(
                                        f"ID: {coleta.id}, Cliente: {coleta.customer_name}, Endereço: {coleta.address}, "
                                        f"Pacotes: {coleta.packages}, Prioridade: {coleta.priority.value}, "
                                        f"Status: {coleta.status.value}"
                                    )
                        case "2":
                            input_priority = input(
                                "Digite a Prioridade (1. baixa, 2. normal, 3. alta):  "
                            ).strip()
                            register_priority = ""
                            match input_priority:
                                case "1":
                                    register_priority = PriorityEnum.LOW
                                case "2":
                                    register_priority = PriorityEnum.NORMAL
                                case "3":
                                    register_priority = PriorityEnum.HIGH
                                case "":
                                    print(
                                        "Opção inválida, nenhuma prioridade foi digitada."
                                    )
                                    continue
                                case _:
                                    print("Opção inválida.")
                                    continue

                            filtered_coletas = filtrar_coleta(
                                "priority", register_priority
                            )
                            if not filtered_coletas:
                                print(
                                    "Nenhuma coleta encontrada para a prioridade informada."
                                )
                            else:
                                for coleta in filtered_coletas:
                                    print(
                                        f"ID: {coleta.id}, Cliente: {coleta.customer_name}, Endereço: {coleta.address}, "
                                        f"Pacotes: {coleta.packages}, Prioridade: {coleta.priority.value}, "
                                        f"Status: {coleta.status.value}"
                                    )
                        case "3":
                            name = input("Digite o Nome do Cliente:  ")
                            filtered_coletas = filtrar_coleta("name", name)
                            if not filtered_coletas:
                                print(
                                    "Nenhuma coleta encontrada para o cliente informado."
                                )
                            else:
                                for coleta in filtered_coletas:
                                    print(
                                        f"ID: {coleta.id}, Cliente: {coleta.customer_name}, Endereço: {coleta.address}, "
                                        f"Pacotes: {coleta.packages}, Prioridade: {coleta.priority.value}, "
                                        f"Status: {coleta.status.value}"
                                    )
                        case _:
                            print("Opção inválida. Tente novamente.")
                except ValueError:
                    print("Oops!  Valor Invalido. Tente novamente...")
                except FilterValueError as err:
                    print(f"Oops! {err}")

            case "4":
                # 4. Atualizar status da coleta
                try:
                    status_id = int(input("Digite o Id da Coleta:  "))
                    show_costumer = get_coleta_by_id(status_id)

                    new_status = input(
                        f"Digite o novo status de {show_costumer.customer_name}, id: {show_costumer.id} (1. Pendente, 2. Em rota, 3. Coletado, 4. Cancelado):  "
                    ).strip()

                    match new_status:
                        case "1":
                            new_status = StatusEnum.PENDING
                        case "2":
                            new_status = StatusEnum.IN_ROUTE
                        case "3":
                            new_status = StatusEnum.COLLECTED
                        case "4":
                            new_status = StatusEnum.CANCELED
                        case _:
                            print("Opção inválida")
                            continue

                    updated_coleta = atualizar_status(status_id, new_status)
                    print(
                        f"Novo Status da coleta de {updated_coleta.customer_name}, "
                        f"id: {updated_coleta.id} atualizado com sucesso! "
                        f"Status: {updated_coleta.status.value} "
                    )
                except ValueError:
                    print("Oops!  Valor Invalido. Tente novamente...")
                except WrongIdError as err:
                    print(f"Oops! {err}")

            case "5":
                # 5. Remover coleta
                try:
                    coleta_to_remove = int(input("Digite o Id da Coleta:  "))

                    show_coleta = get_coleta_by_id(coleta_to_remove)
                    confirmation = (
                        input(
                            f"Coleta de {show_coleta.customer_name}, id: {show_coleta.id} será removida. Deseja continuar? (s/n):  "
                        )
                        .strip()
                        .lower()
                    )

                    match confirmation:
                        case "s":
                            remover_coleta(coleta_to_remove)
                            print(
                                f"Coleta de {show_coleta.customer_name}, id: {show_coleta.id} removida com sucesso!"
                            )
                        case "n":
                            print("Remoção cancelada.")
                            continue
                        case _:
                            print("Opção inválida. Remoção cancelada.")
                            continue

                except ValueError:
                    print("Oops!  Valor Invalido. Tente novamente...")
                except WrongIdError as err:
                    print(f"Oops! {err}")

            case "0":
                print("Saindo do programa...")
                break
            case _:
                print("Opção inválida. Tente novamente.")
