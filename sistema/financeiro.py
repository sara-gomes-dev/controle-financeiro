from sistema.arquivos import salvar_dados

def ler_valor(mensagem):
    while True:
        try:
            valor = float(input(mensagem))
            if valor <= 0:
                print("❗ Digite um valor maior que zero.")
            else:
                return valor
        except ValueError:
            print("❗ Valor inválido. Digite apenas números.")

def adicionar_receita(dados):
    valor = ler_valor("Valor da receita: R$ ")
    descricao = input("Descrição: ")
    dados["receitas"].append({"valor": valor, "descricao": descricao})
    salvar_dados(dados)
    print("✅ Receita salva!")

def adicionar_despesa(dados):
    valor = ler_valor("Valor da despesa: R$ ")
    descricao = input("Descrição: ")
    dados["despesas"].append({"valor": valor, "descricao": descricao})
    salvar_dados(dados)
    print("❌ Despesa salva!")

def ver_saldo(dados):
    total_receitas = sum(r["valor"] for r in dados["receitas"])
    total_despesas = sum(d["valor"] for d in dados["despesas"])
    saldo = total_receitas - total_despesas

    print(f"\n💰 Total de receitas: R$ {total_receitas:.2f}")
    print(f"💸 Total de despesas: R$ {total_despesas:.2f}")
    print(f"📊 Saldo atual: R$ {saldo:.2f}")

def listar_movimentacoes(dados):
    if not dados["receitas"] and not dados["despesas"]:
        print("\n⚠️ Nenhuma movimentação registrada.")
        return

    print("\n📈 RECEITAS")
    for r in dados["receitas"]:
        print(f"- {r['descricao']}: R$ {r['valor']:.2f}")

    print("\n📉 DESPESAS")
    for d in dados["despesas"]:
        print(f"- {d['descricao']}: R$ {d['valor']:.2f}")
