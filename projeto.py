# SISTEMA CLÍNICA VIDA+ 

def cadastrar_paciente(pacientes):
    print("\n=== Cadastro de Paciente ===")
    nome = input("Nome do paciente: ").strip()

    # Garantir que a idade seja um número válido
    while True:
        try:
            idade = int(input("Idade: "))
            if idade <= 0:
                print("A idade deve ser um número positivo.")
                continue
            break  # Sai do loop quando a idade for válida
        except ValueError:
            print("Digite uma idade válida (apenas números).")

    telefone = input("Telefone: ").strip()

    paciente = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone
    }

    pacientes.append(paciente)
    print("✅ Paciente cadastrado com sucesso!")


def ver_estatisticas(pacientes):
    print("\n=== Estatísticas ===")
    if not pacientes:
        print("Nenhum paciente cadastrado ainda.")
        return

    total = len(pacientes)
    media_idade = sum(p["idade"] for p in pacientes) / total
    mais_novo = min(pacientes, key=lambda x: x["idade"])
    mais_velho = max(pacientes, key=lambda x: x["idade"])

    print(f"Total de pacientes: {total}")
    print(f"Idade média: {media_idade:.1f} anos")
    print(f"Mais novo: {mais_novo['nome']} ({mais_novo['idade']} anos)")
    print(f"Mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos)")


def buscar_paciente(pacientes):
    nome_busca = input("\nDigite o nome do paciente que deseja buscar: ").strip().lower()
    encontrados = [p for p in pacientes if p["nome"].lower() == nome_busca]

    if encontrados:
        for p in encontrados:
            print(f"\nNome: {p['nome']}")
            print(f"Idade: {p['idade']}")
            print(f"Telefone: {p['telefone']}")
    else:
        print("Paciente não encontrado.")


# Programa principal
def main():
    pacientes = []

    while True:
        print("\n=== MENU ===")
        print("1. Cadastrar paciente")
        print("2. Ver estatísticas")
        print("3. Buscar paciente")
        print("4. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_paciente(pacientes)
        elif opcao == "2":
            ver_estatisticas(pacientes)
        elif opcao == "3":
            buscar_paciente(pacientes)
        elif opcao == "4":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
