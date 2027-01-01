
# Whispering Garden
 
Peony é uma fada guardiã do Jardim das Estações, um mundo mágico onde cada região representa uma das quatro estações do ano. Para restaurar a harmonia, você ajudará Peony a viajar pelos quatro mundos das Estações, derrotar inimigos e devolver o equilíbrio ao seu lar encantado.
 
Projeto desenvolvido por **Mariana Machado** e **Judite Rangel**, na disciplina Developer Life, do curso de Ciência da Computação do Insper.
 
## Trailer

[Assista ao trailer no YouTube](https://www.youtube.com/watch?v=aqeAi5quA2o)
 
## Capturas de tela
 
### Tela inicial
![Tela inicial de Whispering Garden](img/img_tela_inicial.png)
 
### As quatro estações
 
| Verão | Outono |
|---|---|
| ![Fase de verão](img/img_verao.png) | ![Fase de outono](img/img_outono.png) |
| **Inverno** | **Primavera** |
| ![Fase de inverno](img/img_inverno.png) | ![Fase de primavera](img/img_primavera.png) |
 
## Como executar
 
É preciso ter o Python 3 instalado. Clone o repositório e, na pasta do projeto, execute:
 
```bash
pip install pygame pytmx
python jogo.py
```
 
No Mac e no Linux, use `pip3` e `python3`.
 
## Controles

| Tecla | Ação |
|---|---|
| `A` / `D` ou setas para os lados | Andar |
| `W` ou seta para cima | Pular |
| `Espaço` | Lançar poder |
| `ESC` | Sair |
 
## Como jogar
 
Atravesse cada fase até a **porta encantada** para avançar à próxima estação.

Peony começa com **3 vidas**. Ela perde uma ao encostar em um **inimigo** ou em um **espinho**, e também ao cair do cenário. Depois de um golpe, fica invencível por 2 segundos. Se as vidas acabarem, o jogo reinicia. A cada fase uma **vida extra** é adicionada.
 
Pelo caminho há três tipos de inimigos: **mariposas**, **caracóis** e **sapos**. Para derrotá-los, é preciso atingir cada um duas vezes com o poder de Peony.
