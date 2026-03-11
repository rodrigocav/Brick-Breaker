# Breakout - Jogo de Brick Breaker

## 🎮 Descrição do Projeto

Este projeto consiste na implementação de um **jogo de Breakout (Brick Breaker)** utilizando a linguagem **Python** e a biblioteca **Pygame**.  
O objetivo do jogo é **controlar uma barra** localizada na parte inferior da tela para rebater a bola e destruir todos os blocos coloridos antes que a bola caia.

O jogo é projetado como um **trabalho acadêmico de Computação Gráfica**, permitindo que conceitos de **movimento de objetos, colisões, loops e eventos de teclado** sejam aplicados na prática.

---

## 🛠 Tecnologias Utilizadas

- **Python 3** – Linguagem de programação de alto nível, fácil de aprender e muito utilizada em projetos acadêmicos.  
- **Pygame** – Biblioteca para desenvolvimento de jogos em Python, que fornece recursos gráficos, captura de eventos e gerenciamento de janelas.

---

## ⚙️ Como Jogar

1. Execute o arquivo `breakout.py` com Python 3.  
2. Use as **setas esquerda (←) e direita (→)** para mover a barra.  
3. Rebata a **bola** para destruir todos os blocos.  
4. Se a bola cair abaixo da barra, o jogo termina.  
5. Pontuação: cada bloco destruído vale **10 pontos**.  
6. Vitória: quando todos os blocos forem destruídos.  
7. Game Over: quando a bola cair da tela.

---

## 🧩 Estrutura do Código

O projeto é organizado em três classes principais:

- `Barra` – Representa a barra controlada pelo jogador.  
- `Bola` – Representa a bola que se move e rebate nas superfícies.  
- `Bloco` – Representa cada bloco que pode ser destruído.

Além disso, há uma função auxiliar:

- `criar_blocos()` – Gera a disposição inicial dos blocos coloridos na tela.

O **loop principal do jogo** atualiza constantemente a posição da barra e da bola, verifica colisões, atualiza a pontuação e renderiza os elementos na tela.

---

## 📌 Observações

- O projeto é **para um jogador**.  
- É um ótimo exercício para praticar **lógica de programação, manipulação gráfica e controle de eventos**.  
- Pode ser expandido com melhorias, como aumento de velocidade progressivo, efeitos sonoros ou power-ups.

---

## 📚 Referências

- PYTHON SOFTWARE FOUNDATION. Documentação oficial do Python. Disponível em: [https://www.python.org/doc/](https://www.python.org/doc/). Acesso em: 11 mar. 2026.  
- COMUNIDADE PYGAME. Documentação oficial do Pygame. Disponível em: [https://www.pygame.org/docs/](https://www.pygame.org/docs/). Acesso em: 11 mar. 2026.  
- SHIRLEY, Peter; MARSCHNER, Steve. *Fundamentos de Computação Gráfica*. 4. ed. Boca Raton: CRC Press, 2015.  