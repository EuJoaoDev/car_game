# 🏎️ Lendas do Asfalto

Bem-vindo ao **Lendas do Asfalto**, um mini-RPG de corrida de rua totalmente em modo texto, desenvolvido em **Python**.  
Este projeto foi criado como um exercício prático para solidificar conceitos fundamentais de programação, transformando lógica de `if/else`, loops e estruturas de dados em um jogo interativo e divertido.

Assuma o volante de um carro modesto, dispute corridas para ganhar dinheiro, desvie de perigos, aprimore seu veículo na oficina e torne-se uma **lenda das ruas**!

---

## 🏁 Gameplay

A experiência do jogo é totalmente baseada no **terminal**. O jogador toma decisões digitando as opções numéricas correspondentes às ações que deseja realizar.

### Exemplo de gameplay
```text
--- Trecho 2 de 3 ---
Uma CURVA FECHADA pela frente!
[1] Frear e contornar com segurança
[2] Tentar um drift arriscado!
> 2
Drift perfeito! Você corta a curva e ganha muita vantagem!
Progresso: Você 180m - Marcia do Gol Bolinha 145m
```

---

## ✨ Features

- **Corridas Dinâmicas:** Cada corrida é dividida em trechos, com eventos aleatórios como retas e curvas.
- **Sistema de Decisão:** Suas escolhas durante a corrida impactam diretamente seu desempenho e o resultado final.
- **Atributos do Veículo:** Gerencie e aprimore **Velocidade Máxima**, **Manobrabilidade**, **Durabilidade** e cargas de **Nitro**.
- **Loja e Oficina:** Use o dinheiro ganho nas vitórias para comprar novas peças e reparar os danos do seu carro.
- **Progressão Simples:** Sinta a evolução do seu carro ao transformá-lo de um veículo comum em um **monstro do asfalto**.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3:** O jogo é construído inteiramente com Python puro, sem a necessidade de bibliotecas externas.

---

## 🚀 Como Executar o Projeto

### Pré-requisitos
- Ter o **Python 3** instalado no computador.

### Passos

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/EuJoaoDev/car_game.git
   ```

2. **Navegue até o diretório do projeto:**
   ```bash
   cd car_game
   ```

3. **Execute o script Python:**
   ```bash
   python rpg_corrida.py
   ```
   > Este comando assume que o arquivo principal se chama `rpg_corrida.py`.

✅ Pronto! O jogo começará a ser executado diretamente no seu terminal.

---

## 🏛️ Estrutura do Código

O projeto foi desenvolvido com uma estrutura simples e focada no aprendizado:

- **Loop Principal (`while True`):** Um loop infinito que serve como o motor do jogo, mantendo o menu principal sempre ativo.
- **Lógica Condicional (`if`/`elif`/`else`):** Utilizada para gerenciar todas as escolhas do jogador, desde o menu principal até as decisões durante a corrida e na loja.
- **Estruturas de Dados:**
  - **Listas:** Para armazenar os nomes dos rivais e os tipos de eventos da corrida.
  - **Dicionários:** Uma lista de dicionários organiza as peças à venda na loja, agrupando propriedades como **nome**, **preço**, **bônus** etc.

---

## 👤 Autor

Feito por **João (EuJoaoDev)**.

---

## 📄 Licença

Este projeto está sob a licença **MIT**.
