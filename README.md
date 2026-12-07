# 🇧🇷 Tradução PT-BR — *The Machine* (Game Boy Color)

**Traduzido por: Ravi_Avnish**

Patch **100% traduzido para Português Brasileiro** do clássico moderno *The Machine* (Game Boy Color), feito por um grande fã da obra com o objetivo de tornar essa experiência inesquecível acessível para quem não domina o inglês — sem fins lucrativos e sem perder nada do que torna o jogo especial.

> [!IMPORTANT]
> **Este repositório NÃO contém nenhuma ROM do jogo.**
> Para jogar em português, você precisa possuir uma cópia original de *The Machine* (adquirida oficialmente na página do autor no **itch.io** ou na **Incube8 Games**) e aplicar o patch `.bps` nela.

---

## Sobre a Tradução (100% Completa)
* **Fidelidade total à experiência original:** Todos os **7.707 textos ativos** do jogo foram traduzidos e revisados — diálogos, dezenas de rotas e mais de 25 finais, menus, jornais, conquistas e pistas de puzzles.
* **Peso, intenção e estilo preservados:** Cada fala foi adaptada respeitando o impacto dramático, a acidez satírica, o ritmo das conversas, gírias, rimas e trocadilhos originais, sem cortes bruscos que estraguem a imersão.
* **Suporte a múltiplas páginas (`<PAGE>`):** Quando uma frase em português precisava de mais espaço para manter o sentido e o peso original, foi implementada paginação nativa em Assembly (SM83) na caixa de diálogo — basta apertar **A** para continuar lendo naturalmente.
* **Fonte 8×8 adaptada com `Ç`, `ç` e acentuação:** Os caracteres em português foram desenhados diretamente na grade pixel-art `8×8` original do jogo, mantendo a estética autêntica de Game Boy Color.
* **100% fiel ao hardware (2 MB):** Mantém os exatos **2 MB** originais da ROM, rodando perfeitamente em **Game Boy Color real**, *flashcarts*, Analogue Pocket e qualquer emulador (BGB, SameBoy, mGBA, RetroArch, etc.).

---

## Créditos
* **Obra Original:** *The Machine* — criado por **Ben Jelter** e publicado pela **Incube8 Games**
* **Tradução PT-BR, Revisão e Direção do Projeto:** **Ravi_Avnish** *(projeto de fã sem fins lucrativos e sem afiliação comercial)*

---

## Verificação da ROM Original (antes de aplicar o patch)
O patch `The Machine (PT-BR).bps` deve ser aplicado sobre a ROM original com os seguintes dados:
* **Tamanho:** `2.097.152 bytes` (2 MB)
* **CRC32:** `DA01EB3E`
* **MD5:** `AB53EF7CCB86B83FAC22366979675ACB`
* **SHA-1:** `CD9A27077BA7ED49D2F2878577CB6FF005D6F785`

*(Após aplicar o patch, a ROM gerada terá **exatos 2 MB** e CRC32 `D6D0BB01`).*

---

## Como Aplicar o Patch (3 formas fáceis)

### Opção 1: Pelo navegador (sem instalar nada — PC e celular)
1. Acesse um patcher online de BPS (ex.: **RomPatcher.js**).
2. Em **ROM file**, selecione a sua `The Machine.gbc` original.
3. Em **Patch file**, selecione o arquivo `The Machine (PT-BR).bps`.
4. Clique em **Apply patch** e baixe o jogo traduzido!

### Opção 2: No Windows (usando o aplicador incluso)
1. Baixe os arquivos da **Release v1.0** e extraia tudo em uma pasta.
2. Coloque a sua ROM original `The Machine.gbc` dentro da mesma pasta (ou arraste ela para cima de `Aplicar_Traducao.bat`).
3. Dê dois cliques em `Aplicar_Traducao.bat` *(requer Python 3 instalado)*.
4. O arquivo `The Machine (PT-BR).gbc` será gerado e validado automaticamente.

### Opção 3: Floating IPS (Flips) ou RetroArch
* **Flips:** Abra o programa → **Apply Patch** → escolha `The Machine (PT-BR).bps` → escolha sua `The Machine.gbc` → salve como `The Machine (PT-BR).gbc`.
* **RetroArch / Soft-Patch:** Coloque o arquivo `.bps` na mesma pasta da ROM original com exatamente o mesmo nome do arquivo da ROM.
