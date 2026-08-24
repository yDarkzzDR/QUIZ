import time
from quiz import perguntas_quiz  # Importa a lista de perguntas criada por você (Aluno A)

def executar_quiz(perguntas):
    pontuacao = 0
    tempo_inicio = time.time()  # Inicia o cronômetro

    for i, q in enumerate(perguntas, 1):
        print(f"\nQuestão {i}: {q['pergunta']}")
        for alt in q['alternativas']:
            print(alt)

        # Validação da resposta do usuário
        resposta = input("Escolha sua alternativa (A, B, C ou D): ").strip().upper()

        while resposta not in ["A", "B", "C", "D"]:
            print("Alternativa inválida! Digite apenas A, B, C ou D.")
            resposta = input("Escolha sua alternativa (A, B, C ou D): ").strip().upper()

        # Feedback de acertos
        if resposta == q['gabarito']:
            print("Resposta Correta! +1 ponto.")
            pontuacao += 1
        else:
            print(f"Resposta Incorreta. A alternativa correta era: {q['gabarito']}")

    tempo_fim = time.time()  # Encerra o cronômetro
    tempo_total = round(tempo_fim - tempo_inicio, 2)

    # Exibição da pontuação final e tempo gasto
    print("\n--- FIM DO QUIZ ---")
    print(f"Sua pontuação final: {pontuacao} de {len(perguntas)}")
    print(f"Tempo total: {tempo_total} segundos")

executar_quiz(perguntas_quiz)