from .models import PriorityEnum, StatusEnum
from .service import (
    RegisterError,
    atualizar_status,
    cadastrar_coleta,
    filtrar_coleta,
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
                listar_coletas()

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
                            filtrar_coleta("status", the_status)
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

                            filtrar_coleta("priority", register_priority)
                        case "3":
                            input_data = input("Digite o Nome do Cliente:  ")
                            filtrar_coleta("name", input_data)
                        case _:
                            print("Opção inválida. Tente novamente.")
                except ValueError:
                    print("Oops!  Valor Invalido. Tente novamente...")

            case "4":
                # 4. Atualizar status da coleta
                try:
                    status_id = int(input("Digite o Id da Coleta:  "))

                    new_status = input(
                        "Digite o novo status (1. Pendente, 2. Em rota, 3. Coletado, 4. Cancelado):  "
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

                    atualizar_status(status_id, new_status)
                except ValueError:
                    print("Oops!  Valor Invalido. Tente novamente...")

            case "5":
                # 5. Remover coleta
                try:
                    remove_coleta = int(input("Digite o Id da Coleta:  "))

                    remover_coleta(remove_coleta)
                except ValueError:
                    print("Oops!  Valor Invalido. Tente novamente...")

            case "0":
                print("Saindo do programa...")
                break
            case _:
                print("Opção inválida. Tente novamente.")
