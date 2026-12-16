# 🇧🇷 Tradução PT-BR — *The Machine* (Game Boy Color)

**Traduzido por: Ravi_Avnish**

Oi! Eu sou o **Ravi_Avnish**, sou um grande fã dessa obra incrível que é *The Machine* e criei este patch com a tradução **100% completa para Português Brasileiro**. Como o jogo tem muito texto e uma história cheia de escolhas, muita gente aqui no Brasil acaba não conseguindo aproveitar por causa da barreira do inglês — então fiz esse projeto por puro carinho ao jogo e sem nenhum fim lucrativo, para que mais pessoas possam viver essa experiência por completo.

> [!IMPORTANT]
> **Este repositório NÃO contém nenhuma ROM do jogo.**
> Para jogar em português, você precisa possuir uma cópia original de *The Machine* e aplicar o patch `.bps` nela.
>
> **Onde adquirir o jogo oficial e apoiar o criador:**
> * **Site Oficial:** https://themachinegame.com
> * **Loja Oficial (Incube8 Games — Digital e Cartucho Físico):** https://incube8games.com/products/the-machine-gbc
> * **Página do Autor (Ben Jelter no itch.io):** https://benjelter.itch.io/the-machine

---

## Sobre a Minha Tradução (100% Completa)
* **Experiência preservada:** Traduzi todos os **7.707 textos ativos** do jogo — todos os diálogos, rotas, mais de 25 finais, menus, jornais, conquistas e pistas de puzzles.
* **Peso, intenção e estilo:** Tive todo o cuidado de manter o impacto das falas, o humor ácido, as gírias, as rimas e os trocadilhos originais, evitando cortes secos que estragassem a imersão.
* **Múltiplas páginas de diálogo (`<PAGE>`):** Sempre que uma frase em português ficava maior para manter o sentido e o peso original, adicionei paginação nativa em Assembly (SM83) dentro da caixa de diálogo — basta apertar **A** para continuar lendo naturalmente.
* **Fonte 8×8 com `Ç`, `ç` e acentos:** Desenhei os caracteres em português diretamente na grade pixel-art `8×8` original do jogo para manter a estética clássica do Game Boy Color.
* **Compatível com hardware real (2 MB):** A ROM final continua com os exatos **2 MB** originais, rodando perfeitamente em **Game Boy Color real**, *flashcarts*, Analogue Pocket e qualquer emulador (BGB, SameBoy, mGBA, RetroArch, etc.).

---

## Testes, Bugs e Contato
Como o jogo tem muitas rotas e finais diferentes, **peço que você teste e entre em contato comigo caso encontre qualquer bug, glitch visual, texto cortado ou erro de tradução!**

* **Aqui pelo GitHub:** Abra uma **Issue** na aba *Issues* deste repositório informando em qual cena/capítulo o erro aconteceu (se puder mandar um print, ajuda muito!).
* **Contato direto:** Pode me chamar também pelo meu perfil **[@RaviAvnish](https://github.com/RaviAvnish)**.

---

## Créditos
* **Obra Original:** *The Machine* — criado por **Ben Jelter** e publicado pela **Incube8 Games**
* **Tradução PT-BR, Revisão e Direção:** **Ravi_Avnish** *(projeto independente de fã, gratuito e sem afiliação comercial)*

---

## Verificação da ROM Original (antes de aplicar o patch)

### Versão Principal — v1.2.2 / Incube8 Games (`The Machine (PT-BR).bps`)
O patch principal `The Machine (PT-BR).bps` deve ser aplicado sobre a ROM oficial atual (`The Machine (U) [C].gbc` — v1.2.2 / Incube8 Games) com os seguintes dados:
* **Tamanho:** `2.097.152 bytes` (2 MB)
* **CRC32:** `2982E9CC`
* **MD5:** `FF2D94F1BC58472C3115E96F7A33F6DF`
* **SHA-1:** `EE5947590E71C907CFA77E1595C49057C4878EB8`

*(Após aplicar o patch, a ROM gerada terá **exatos 2 MB** e CRC32 `C5B753CF`).*

### Versão Legada — Revisão Anterior (`The Machine (PT-BR) [Legacy DA01EB3E].bps`)
Se a sua ROM for de uma revisão anterior com os dados abaixo, utilize o arquivo secundário `The Machine (PT-BR) [Legacy DA01EB3E].bps` disponível na Release:
* **Tamanho:** `2.097.152 bytes` (2 MB)
* **CRC32:** `DA01EB3E`
* **MD5:** `AB53EF7CCB86B83FAC22366979675ACB`
* **SHA-1:** `CD9A27077BA7ED49D2F2878577CB6FF005D6F785`

*(Após aplicar o patch legado, a ROM gerada terá **exatos 2 MB** e CRC32 `D6D0BB01`).*

---

## Como Aplicar o Patch (3 formas fáceis)

### Opção 1: Pelo navegador (sem instalar nada — PC e celular)
1. Acesse um patcher online de BPS (ex.: **RomPatcher.js**).
2. Em **ROM file**, selecione a sua `The Machine (U) [C].gbc` original.
3. Em **Patch file**, selecione o arquivo `The Machine (PT-BR).bps`.
4. Clique em **Apply patch** e baixe o jogo traduzido!

### Opção 2: No Windows (usando o aplicador incluso)
1. Baixe os arquivos da **Release v1.1** e extraia tudo em uma pasta.
2. Coloque a sua ROM original `The Machine (U) [C].gbc` dentro da mesma pasta (ou arraste ela para cima de `Aplicar_Traducao.bat`).
3. Dê dois cliques em `Aplicar_Traducao.bat` *(requer Python 3 instalado)*.
4. O arquivo `The Machine (PT-BR).gbc` será gerado e validado automaticamente *(o script também detecta automaticamente se a sua ROM for a revisão `DA01EB3E` e seleciona o patch legado)*.

### Opção 3: Floating IPS (Flips) ou RetroArch
* **Flips:** Abra o programa → **Apply Patch** → escolha `The Machine (PT-BR).bps` → escolha sua `The Machine (U) [C].gbc` → salve como `The Machine (PT-BR).gbc`.
* **RetroArch / Soft-Patch:** Coloque o arquivo `.bps` na mesma pasta da ROM original com exatamente o mesmo nome do arquivo da ROM.
