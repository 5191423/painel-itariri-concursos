"""
Projeto: Painel Municipal de Itariri (SP) & Simulador de Concursos
Autor: Estudante de Ciência da Computação (UNINTER)
Objetivo: Praticar estruturas de dados, menus interativos e análise
de indicadores locais (política, cidadania, cultura/religião e concursos).
"""

# Estrutura de dados ilustrativa para demonstração técnica.
# Nota: Pode ser atualizada com dados oficiais do IBGE, TSE e Prefeitura.
DADOS_MUNICIPIO = {
    "nome": "Itariri",
    "estado": "São Paulo (SP)",
    "regiao": "Vale do Ribeira",
    "temas_civicos": {
        "Politica e Cidadania": (
            "Acompanhamento de leis municipais, orçamento participativo, "
            "atuação da Câmara Municipal e transparência pública (Portal da Transparência)."
        ),
        "Religiao e Diversidade": (
            "Análise cultural e histórica da pluralidade religiosa no município "
            "(matrizes cristãs, evangélicas, espíritas e tradições locais), "
            "promovendo respeito e convivência comunitária."
        ),
        "Concursos Publicos": (
            "Preparação focada em editais da Prefeitura e Câmara de Itariri: "
            "Língua Portuguesa, Matemática, Conhecimentos Locais e Informática."
        ),
    },
}

QUESTOES_SIMULADO = [
    {
        "tema": "Conhecimentos Locais",
        "pergunta": "Em qual região do estado de São Paulo está localizado o município de Itariri?",
        "opcoes": ["A) Vale do Paraíba", "B) Vale do Ribeira", "C) Grande ABC", "D) Alta Mogiana"],
        "correta": "B",
    },
    {
        "tema": "Política e Administração Pública",
        "pergunta": "Qual princípio da Administração Pública exige que atos oficiais e gastos municipais sejam divulgados ao cidadão?",
        "opcoes": ["A) Sigilo", "B) Publicidade", "C) Informalidade", "D) Exclusividade"],
        "correta": "B",
    },
    {
        "tema": "Ética e Diversidade",
        "pergunta": "De acordo com a Constituição Federal de 1988, o Estado brasileiro em relação às religiões é:",
        "opcoes": ["A) Laico (garante liberdade religiosa)", "B) Confessional", "C) Restritivo", "D) Obrigatório"],
        "correta": "A",
    },
    {
        "tema": "Informática (Concursos)",
        "pergunta": "Qual atalho de teclado no Windows é usado para copiar um texto selecionado?",
        "opcoes": ["A) Ctrl + V", "B) Ctrl + X", "C) Ctrl + C", "D) Ctrl + Z"],
        "correta": "C",
    },
]

def exibir_panorama():
    print("\n" + "=" * 60)
    print(f"PANORAMA: {DADOS_MUNICIPIO['nome'].upper()} - {DADOS_MUNICIPIO['estado']}")
    print(f"Região: {DADOS_MUNICIPIO['regiao']}")
    print("=" * 60)
    for tema, descricao in DADOS_MUNICIPIO["temas_civicos"].items():
        print(f"\n📌 {tema}:\n   {descricao}")
    print("\n" + "=" * 60)

def executar_simulado():
    print("\n" + "=" * 60)
    print("SIMULADO: CONCURSOS PÚBLICOS MUNICIPAIS (ITARIRI/SP)")
    print("=" * 60)
    acertos = 0

    for i, q in enumerate(QUESTOES_SIMULADO, start=1):
        print(f"\n[{i}/{len(QUESTOES_SIMULADO)}] Tema: {q['tema']}")
        print(q["pergunta"])
        for opcao in q["opcoes"]:
            print(f"  {opcao}")

        resposta = input("Sua resposta (A, B, C ou D): ").strip().upper()
        if resposta == q["correta"]:
            print("✅ Resposta correta!")
            acertos += 1
        else:
            print(f"❌ Incorreta. A alternativa correta é: {q['correta']}")

    percentual = (acertos / len(QUESTOES_SIMULADO)) * 100
    print("\n" + "-" * 60)
    print(f"Resultado Final: {acertos}/{len(QUESTOES_SIMULADO)} acertos ({percentual:.0f}%)")
    if percentual >= 75:
        print("Excelente desempenho! Continue revisando os editais municipais.")
    else:
        print("Bom começo! Revise os temas em que houve erro e tente novamente.")
    print("-" * 60)

def menu():
    while True:
        print("\n--- PAINEL ITARIRI (SP) & CONCURSOS ---")
        print("1. Ver panorama (Política, Religião e Cidadania)")
        print("2. Iniciar Simulado para Concursos Municipais")
        print("0. Sair")
        escolha = input("Escolha uma opção: ").strip()

        if escolha == "1":
            exibir_panorama()
        elif escolha == "2":
            executar_simulado()
        elif escolha == "0":
            print("Encerrando o programa. Bons estudos!")
            break
        else:
            print("⚠️ Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()
