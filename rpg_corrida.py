# Módulo para gerar aleatoriedade no jogo
import random

# --- CONFIGURAÇÃO INICIAL DO JOGO ---
nome_carro = "Peugeot 206"
velocidade_max = 150
manobrabilidade = 6
durabilidade = 100
nitro = 1
dinheiro = 500

# Lista de dicionários para os itens da loja
pecas_a_venda = [
    {"id": 1, "nome": "Motor V6 Turbo", "preco": 1200, "atributo": "velocidade_max", "bonus": 25},
    {"id": 2, "nome": "Pneus Esportivos", "preco": 800, "atributo": "manobrabilidade", "bonus": 2},
    {"id": 3, "nome": "Kit Nitro Extra", "preco": 1000, "atributo": "nitro", "bonus": 1}
]

# Lista de oponentes
rivais = ["Marcos do Chevette", "Marcia do Gol Bolinha", "Pedrão do Opala", "Matheus do Fusca", "Brenda da Saveiro"]

# --- MENSAGEM DE BOAS-VINDAS ---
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

# --- LOOP PRINCIPAL DO JOGO ---
while True:
    print("\nO que você quer fazer?")
    print("[1] Procurar uma Corrida")
    print("[2] Ir para a Loja de Peças")
    print("[3] Ver Status do Carro")
    print("[4] Sair do Jogo")
    
    escolha = input("> ")
    
    # --- LÓGICA DA CORRIDA ---
    if escolha == "1":
        # Impede o jogador de correr com o carro muito danificado
        if durabilidade <= 30:
            print(f"\nSeu carro está muito danificado ({durabilidade} de durabilidade)! Vá para a loja antes de correr.")
            continue

        rival_escolhido = random.choice(rivais)
        print(f"\nVocê encontrou {rival_escolhido} para uma corrida!")
        print("A poeira levanta... E a corrida começa!")
        
        # Variáveis da corrida
        distancia_sua = 0
        distancia_rival = 0
        recompensa_corrida = 500
        eventos_corrida = ["reta", "curva", "reta"]
        
        # Loop que controla os 3 trechos da corrida
        for trecho in range(1, 4):
            print(f"\n--- Trecho {trecho} de 3 ---")
            
            # Sorteia o evento do trecho (reta ou curva)
            evento_sorteado = random.choice(eventos_corrida)
            
            # Lógica para evento de RETA
            if evento_sorteado == "reta":
                print("É uma RETA LONGA!")
                print("[1] Acelerar normalmente")
                print("[2] Usar Nitro")
                decisao_piloto = input("> ")

                if decisao_piloto == "2" and nitro > 0:
                    distancia_sua += int(velocidade_max * 0.8)
                    nitro -= 1
                    print(f"Você usou o NITRO! (Cargas restantes: {nitro})")
                elif decisao_piloto == "1":
                    distancia_sua += int(velocidade_max * 0.5)
                    print("Você pisa fundo, mantendo o ritmo...")
                else:
                    distancia_sua += int(velocidade_max * 0.3)
                    print("Você hesitou e perdeu o embalo!")

            # Lógica para evento de CURVA
            elif evento_sorteado == "curva":
                print("Uma CURVA FECHADA pela frente!")
                print("[1] Frear e contornar com segurança")
                print("[2] Tentar um drift arriscado!")
                decisao_piloto = input("> ")

                if decisao_piloto == "2":
                    # Teste de habilidade baseado na manobrabilidade
                    chance = random.randint(1, 10)
                    if chance <= manobrabilidade:
                        distancia_sua += int(velocidade_max * 0.7)
                        print("Drift perfeito! Você corta a curva e ganha muita vantagem!")
                    else:
                        dano_sofrido = 10
                        durabilidade -= dano_sofrido
                        distancia_sua += int(velocidade_max * 0.2)
                        print(f"Você perdeu o controle! O carro sofreu {dano_sofrido} de dano.")
                else:
                    distancia_sua += int(velocidade_max * 0.4)
                    print("Você contorna a curva com segurança.")

            # Turno do Rival
            distancia_rival += random.randint(60, 80)
            
            # Placar do trecho
            print(f'Progresso: Você {distancia_sua}m - {rival_escolhido} {distancia_rival}m')
        
        # Verificação do vencedor após a corrida
        print("\n--- FIM DA CORRIDA ---")
        if distancia_sua > distancia_rival:
            dinheiro += recompensa_corrida
            print(f"VOCÊ VENCEU! Ganhou ${recompensa_corrida}.")
        elif distancia_rival > distancia_sua:
            print(f"DERROTA! {rival_escolhido} venceu desta vez.")
        else:
            print("Empate! Vocês cruzaram a linha juntos!")
            
    # --- LÓGICA DA LOJA ---
    elif escolha == "2":
        # Loop aninhado para o menu da loja
        while True:
            print("\n--- Tuning do Zé ---")
            print(f"Saldo: ${dinheiro} | Durabilidade: {durabilidade}/100")
            print("[1] Comprar Peças")
            print("[2] Reparar Carro")
            print("[3] Sair da Loja")
            escolha_loja = input("> ")

            # Lógica para comprar itens
            if escolha_loja == "1":
                print("\nPeças à venda:")
                for peca in pecas_a_venda:
                    print(f'[{peca["id"]}] {peca["nome"]} (+{peca["bonus"]} {peca["atributo"]}) - Preço: ${peca["preco"]}')
                
                try:
                    escolha_peca = int(input("Digite o número da peça (ou 0 para voltar): "))
                    if escolha_peca == 0:
                        continue

                    peca_selecionada = next((peca for peca in pecas_a_venda if peca["id"] == escolha_peca), None)
                    
                    if peca_selecionada and dinheiro >= peca_selecionada["preco"]:
                        dinheiro -= peca_selecionada["preco"]
                        
                        if peca_selecionada["atributo"] == "velocidade_max":
                            velocidade_max += peca_selecionada["bonus"]
                        elif peca_selecionada["atributo"] == "manobrabilidade":
                            manobrabilidade += peca_selecionada["bonus"]
                        elif peca_selecionada["atributo"] == "nitro":
                            nitro += peca_selecionada["bonus"]
                            
                        print(f"\nVocê comprou {peca_selecionada['nome']}!")
                    elif peca_selecionada:
                        print("\nDinheiro insuficiente.")
                    else:
                        print("\nPeça não encontrada.")
                except ValueError:
                    print("\nEntrada inválida. Digite um número.")

            # Lógica para reparar o carro
            elif escolha_loja == "2":
                if durabilidade >= 100:
                    print("\nSeu carro já está em perfeitas condições!")
                else:
                    dano_total = 100 - durabilidade
                    custo_reparo = dano_total * 15
                    print(f"\nSeu carro tem {dano_total} de dano. O reparo completo custa ${custo_reparo}.")
                    
                    if input("Deseja confirmar o reparo? (s/n): ").lower() == 's':
                        if dinheiro >= custo_reparo:
                            dinheiro -= custo_reparo
                            durabilidade = 100
                            print("\nSeu carro foi totalmente reparado!")
                        else:
                            print("\nDinheiro insuficiente para o reparo.")

            # Sai do loop da loja
            elif escolha_loja == "3":
                print("Você sai da loja...")
                break
            
            else:
                print("Opção inválida na loja.")
            
    # --- LÓGICA PARA VER STATUS ---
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
        
    # --- LÓGICA PARA SAIR DO JOGO ---
    elif escolha == "4":
        print("Você desliga o motor e guarda o carro na garagem. Até a próxima!")
        break
        
    # --- LÓGICA PARA OPÇÃO INVÁLIDA ---
    else:
        print("Comando inválido. Digite um número de 1 a 4.")