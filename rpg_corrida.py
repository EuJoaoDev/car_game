# Módulo para gerar números e escolhas aleatórias
import random

# --- Atributos Iniciais do Jogador e Carro ---
# Usamos valores fixos para facilitar os testes iniciais do jogo.
nome_carro = "Peugeot 206"
velocidade_max = 150
manobrabilidade = 6 # (Este atributo será usado na próxima aula!)
durabilidade = 100
nitro = 1
dinheiro = 500

# Lista de possíveis oponentes para a corrida
rivais = ["Marcos do Chevette", "Marcia do Gol Bolinha", "Pedrão do Opala", "Matheus do Fusca", "Brenda da Saveiro"]

# --- Mensagem de Boas-Vindas ---
# Criamos e imprimimos o status inicial uma única vez, no começo do jogo.
status_inicial = f"""
--- LENDAS DO ASFALTO ---
Modelo: {nome_carro}
Velocidade Máxima: {velocidade_max} km/h
Manobrabilidade: {manobrabilidade}
Durabilidade: {durabilidade}
Cargas de Nitro: {nitro}
---------------------------
Dinheiro na Carteira: ${dinheiro}
"""
print(status_inicial)

# --- Loop Principal do Jogo ---
# 'while True:' cria um loop que se repete para sempre, mantendo o menu ativo.
while True:
    print("\nO que você quer fazer?")
    print("[1] Procurar uma Corrida")
    print("[2] Ir para a Loja de Peças")
    print("[3] Ver Status do Carro")
    print("[4] Sair do Jogo")
    
    escolha = input("> ")
    
    # --- Lógica da Corrida ---
    if escolha == "1":
        rival_escolhido = random.choice(rivais)
        print(f"\nVocê encontrou {rival_escolhido} para uma corrida!")
        print("A poeira levanta... E a corrida começa!")
        
        distancia_sua = 0
        distancia_rival = 0
        
        # O loop da corrida com 3 trechos
        for trecho in range(1, 4):
            print(f"\n--- Trecho {trecho} de 3 ---")
            
            print("É uma reta longa!")
            print("[1] Acelerar normalmente")
            print("[2] Usar Nitro")
            decisao_piloto = input("> ")

            # --- Turno do Jogador ---
            # Verificamos a escolha do piloto e calculamos seu avanço.
            if decisao_piloto == "2" and nitro > 0:
                print("Você usou uma carga de NITRO! O carro dispara!")
                distancia_sua += int(velocidade_max * 0.8)
                nitro -= 1 # Gasta uma carga de nitro
                print(f"(Cargas de Nitro restantes: {nitro})")
            elif decisao_piloto == "1":
                print("Você pisa fundo, mantendo o ritmo...")
                distancia_sua += int(velocidade_max * 0.5)
            else:
                # Cobre a opção "2" sem nitro, ou qualquer outra digitação inválida.
                print("Você hesitou ou tentou usar o nitro sem cargas e perdeu o embalo!")
                distancia_sua += int(velocidade_max * 0.3) # Penalidade

            # --- Turno do Rival ---
            # A jogada do rival acontece DEPOIS da sua, de forma independente.
            distancia_rival += random.randint(60, 80)
            
            # Mostra o placar do trecho
            print(f'Progresso: Você {distancia_sua}m - {rival_escolhido} {distancia_rival}m')
        
        # --- Fim do Loop da Corrida ---
        # Verificação do vencedor (executa uma vez, após a corrida terminar)
        print("\n--- FIM DA CORRIDA ---")
        if distancia_sua > distancia_rival:
            print(f"VOCÊ VENCEU {rival_escolhido}!")
            # Futuramente, daremos a recompensa em dinheiro aqui.
        elif distancia_rival > distancia_sua:
            print(f"Foi por pouco, mas {rival_escolhido} venceu desta vez.")
        else:
            print("Empate! Vocês cruzaram a linha juntos!")
            
    # --- Lógica da Loja (Futuro) ---
    elif escolha == "2":
        print("Você dirige até a loja de peças 'Tuning do Zé'...")
        # Futuramente, o código da loja virá aqui.
        
    # --- Lógica para Ver Status ---
    elif escolha == "3":
        status_atualizado = f"""
--- STATUS DO CARRO ---
Modelo: {nome_carro}
Velocidade Máxima: {velocidade_max} km/h
Manobrabilidade: {manobrabilidade}
Durabilidade: {durabilidade}
Cargas de Nitro: {nitro}
---------------------------
Dinheiro na Carteira: ${dinheiro}
"""
        print(status_atualizado)
        
    # --- Lógica para Sair ---
    elif escolha == "4":
        print("Você desliga o motor e guarda o carro na garagem. Até a próxima!")
        break # O comando 'break' quebra o loop 'while True' e encerra o programa.
        
    # --- Lógica para Opção Inválida ---
    else:
        print("Comando inválido. Digite um número de 1 a 4.")