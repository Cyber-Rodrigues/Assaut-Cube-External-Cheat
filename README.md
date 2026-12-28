# AssaultCube External Cheat / Overlay Menu

Projeto educacional desenvolvido em **Python** focado em engenharia reversa, leitura/escrita de memória em ambientes **offline** e criação de **overlay gráfico externo** para o jogo **AssaultCube** (`ac_client.exe`).

> ⚠️ **Aviso Legal:** Este projeto foi desenvolvido estritamente para fins de estudo (programação, manipulação de memória e gráficos 2D) em partidas offline/contra bots. Não utilize em servidores públicos ou jogos competitivos.

---

## 📸 Screenshots

### Overlay em execução (In-Game)
![Overlay em execução](Screenshot_1.jpg)

### ESP Ativo (Box, Names, Health Bar e Crosshair)
![ESP Ativo](Screenshot_4.jpg)

### Menu — Aba Visuals (ESP)
![Menu ESP](Screenshot_3.png)

### Menu — Aba Misc & Config
![Menu Misc](Screenshot_2.png)

---

## ✨ Funcionalidades

### 👁️ ESP (Visuals)
- **Enable ESP:** Ativa ou desativa a renderização do overlay visual.
- **Team Check:** Filtra aliados para exibir apenas inimigos.
- **Box:** Desenha caixas delimitadoras (2D) ao redor dos jogadores.
- **Health Bar:** Barra lateral indicando a vida atual de cada entidade.
- **Names:** Exibe o nome de cada jogador acima da box.
- **Crosshair:** Mira central customizada desenhada pelo overlay.

### 🛠️ Misc & Config
- **Rapid Fire:** Reduz o tempo de recarga/intervalo entre disparos.
- **Infinite Ammo:** Mantém a munição infinita.
- **God Mod:** Mantém a vida do jogador fixa.
- **Fly Hack:** Permite voar livremente pelo mapa.
- **FOV Changer:** Controle deslizante para alterar o campo de visão (ex: `90`).
- **Menu Key:** Tecla de atalho configurável para ocultar/exibir o menu (padrão: `INSERT`).
- **Reset Defaults:** Restaura rapidamente as configurações padrão.

---

## 🏗️ Arquitetura do Projeto

```text
Assaut Cube Cheat/
├── __main__.py       # Ponto de entrada: inicializa a interface (Overlay Menu) e o loop principal
├── cheats.py         # Lógica das funções de Misc (Rapid Fire, Infinite Ammo, God Mod, Fly Hack, FOV)
├── esp.py            # Leitura das entidades, cálculo de projeção 3D→2D e desenho do ESP/Crosshair
├── offsets.py        # Endereços de memória e pointer chains do AssaultCube
└── requirements.txt  # Dependências do projeto
