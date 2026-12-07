# Traducao PT-BR - *The Machine* (Game Boy Color)

Patch nao-oficial de traducao feita por fa de **The Machine** (GBC) para **Portugues Brasileiro**, sem fins lucrativos.

> [!IMPORTANT]
> **Este pacote NAO contem nenhuma ROM do jogo.**
> Para jogar em portugues, voce precisa possuir uma copia original do jogo (adquirida oficialmente na pagina do autor no **itch.io** ou na **Incube8 Games**) e aplicar o arquivo de patch `.bps` nela.

---

## Creditos e Links Oficiais
* **Jogo Original:** *The Machine* — criado por **Ben Jelter** e publicado pela **Incube8 Games**
* **Localizacao PT-BR, fonte acentuada e paginacao:** Projeto de Fa (sem afiliacao comercial)

---

## Verificacao da ROM Original (antes de aplicar o patch)
O patch `The Machine (PT-BR).bps` foi criado especificamente para a seguinte versao:
* **Tamanho:** `2.097.152 bytes` (2 MB)
* **CRC32:** `DA01EB3E`
* **MD5:** `AB53EF7CCB86B83FAC22366979675ACB`
* **SHA-1:** `CD9A27077BA7ED49D2F2878577CB6FF005D6F785`

*(A ROM gerada tera **exatos 2 MB** e CRC32 `D6D0BB01`, compativel com emuladores como BGB, SameBoy, mGBA, RetroArch, Analogue Pocket, flashcarts e cartuchos de 2 MB no GBC real).*

---

## Como Aplicar o Patch (3 formas faceis)

### Opcao 1: Pelo navegador (sem instalar nada — funciona no PC e celular)
1. Acesse um patcher online de BPS (ex.: **RomPatcher.js**).
2. Em **ROM file**, selecione a sua `The Machine.gbc` original.
3. Em **Patch file**, selecione o arquivo `The Machine (PT-BR).bps` desta pasta.
4. Clique em **Apply patch** e baixe o arquivo traduzido!

### Opcao 2: No Windows (usando o script desta pasta)
1. Copie a sua ROM original `The Machine.gbc` para dentro desta pasta (ou arraste ela para cima de `Aplicar_Traducao.bat`).
2. De dois cliques em `Aplicar_Traducao.bat` *(requer Python 3 instalado)*.
3. Sera criado o arquivo `The Machine (PT-BR).gbc` validado automaticamente.

### Opcao 3: Usando o Floating IPS (Flips) ou RetroArch
* **Flips:** Abra o programa -> *Apply Patch* -> escolha `The Machine (PT-BR).bps` -> escolha sua `The Machine.gbc` -> salve como `The Machine (PT-BR).gbc`.
* **RetroArch / Emuladores com Soft-Patch:** Basta colocar `The Machine (PT-BR).bps` com o mesmo nome da sua ROM na pasta do jogo.

---

## Caracteristicas desta Traducao
* **100% dos 7.707 textos ativos traduzidos** (dialogos, finais, menus, pistas e conquistas).
* **Suporte a `Ç`, `ç` e vogais minusculas acentuadas** desenhadas diretamente na grade `8x8` original do jogo.
* **Sistema de paginacao (`<PAGE>`)** em Assembly SM83 para dialogos maiores sem cortar frases.
* **Zero alteracao no tamanho da ROM** (mantidos os 2 MB originais).
