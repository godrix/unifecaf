import sys

# Armazenamento em memória
pecas_db = []
historico_caixas = []
CAPACIDADE_CAIXA = 10

def verificar_aprovacao(peso, cor, comprimento):
    motivos = []
    if not (95 <= peso <= 105):
        motivos.append(f"Peso {peso}g fora (95-105)")
    if cor not in ['azul', 'verde']:
        motivos.append(f"Cor {cor} inválida")
    if not (10 <= comprimento <= 20):
        motivos.append(f"Comp. {comprimento}cm fora (10-20)")
    
    return motivos

def cadastrar_peca():
    print("\n--- Cadastro de Peça ---")
    id_peca = input("ID da peça: ")
    
    if any(p['id'] == id_peca for p in pecas_db):
        print("Erro: ID já cadastrado.")
        return

    try:
        peso = float(input("Peso (g): "))
        cor = input("Cor (azul/verde): ").lower().strip()
        comp = float(input("Comprimento (cm): "))
    except ValueError:
        print("Erro: Dados numéricos inválidos.")
        return

    motivos = verificar_aprovacao(peso, cor, comp)
    status = "Reprovado" if motivos else "Aprovado"
    
    peca = {
        "id": id_peca,
        "peso": peso,
        "cor": cor,
        "comp": comp,
        "status": status,
        "motivos": motivos,
        "caixa": None
    }

    if status == "Aprovado":
        aprovadas_sem_caixa = [p for p in pecas_db if p['status'] == "Aprovado" and p['caixa'] is None]
        
        if len(aprovadas_sem_caixa) + 1 == CAPACIDADE_CAIXA:
            numero_caixa = len(historico_caixas) + 1
            peca['caixa'] = numero_caixa
            
            for p in aprovadas_sem_caixa:
                p['caixa'] = numero_caixa
            
            historico_caixas.append(numero_caixa)
            print(f"✅ CAIXA {numero_caixa} FECHADA COM SUCESSO!")
        else:
            # Apenas adiciona, aguardando fechar caixa
            pass

    pecas_db.append(peca)
    print(f"Peça cadastrada! Status: {status}")

def listar_pecas():
    print("\n--- Listagem de Peças ---")
    if not pecas_db:
        print("Nenhuma peça cadastrada.")
        return
    
    print(f"{'ID':<10} {'Status':<12} {'Caixa':<10} {'Detalhes'}")
    print("-" * 60)
    for p in pecas_db:
        detalhes = str(p['motivos']) if p['motivos'] else "OK"
        caixa = str(p['caixa']) if p['caixa'] else "-"
        print(f"{p['id']:<10} {p['status']:<12} {caixa:<10} {detalhes}")

def remover_peca():
    id_rem = input("\nDigite o ID da peça para remover: ")
    global pecas_db
    
    peca_encontrada = next((p for p in pecas_db if p['id'] == id_rem), None)
    
    if peca_encontrada:
        pecas_db = [p for p in pecas_db if p['id'] != id_rem]
        print("Peça removida com sucesso.")
    else:
        print("Peça não encontrada.")

def listar_caixas():
    print("\n--- Caixas Fechadas ---")
    if not historico_caixas:
        print("Nenhuma caixa fechada até o momento.")
    else:
        for num_caixa in historico_caixas:
            qtd = len([p for p in pecas_db if p['caixa'] == num_caixa])
            print(f"Caixa #{num_caixa}: {qtd} peças (Completa)")

def gerar_relatorio():
    total = len(pecas_db)
    aprovadas = len([p for p in pecas_db if p['status'] == "Aprovado"])
    reprovadas = len([p for p in pecas_db if p['status'] == "Reprovado"])
    caixas = len(historico_caixas)
    
    print("\n" + "="*30)
    print("RELATÓRIO CONSOLIDADO")
    print("="*30)
    print(f"Total Processado : {total}")
    print(f"Aprovadas        : {aprovadas}")
    print(f"Reprovadas       : {reprovadas}")
    print(f"Caixas Fechadas  : {caixas}")
    print("="*30)

def menu():
    while True:
        print("\n=== AUTOMAÇÃO INDUSTRIAL 4.0 ===")
        print("1. Cadastrar nova peça")
        print("2. Listar peças (Aprov/Reprov)")
        print("3. Remover peça")
        print("4. Listar caixas fechadas")
        print("5. Gerar relatório final")
        print("6. Sair")
        
        opcao = input("Escolha: ")
        
        if opcao == '1': cadastrar_peca()
        elif opcao == '2': listar_pecas()
        elif opcao == '3': remover_peca()
        elif opcao == '4': listar_caixas()
        elif opcao == '5': gerar_relatorio()
        elif opcao == '6': 
            print("Encerrando sistema...")
            sys.exit()
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()
