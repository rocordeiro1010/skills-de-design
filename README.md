# Skills de design para o Claude Code

36 skills para criar imagem, marca, apresentação, vídeo e animação com o
Claude Code. São as que eu uso no dia a dia, e um comando instala todas.

22 delas vêm dentro deste repositório, na pasta [`skills/`](skills), cada uma
com a licença do autor. As 14 do Remotion são baixadas do repositório oficial
na hora de instalar, porque a licença delas não permite hospedar cópia. A única
skill que é minha é a `principios-de-movimento`; as outras têm crédito ao autor
na tabela abaixo.

## Antes de começar

- [Claude Code](https://claude.com/claude-code) instalado.
- **git.** No Mac, se não tiver, rode `xcode-select --install`. No Windows,
  instale o [Git for Windows](https://git-scm.com) e rode os comandos abaixo no
  **Git Bash**.
- **Para vídeo:** [Node.js](https://nodejs.org) 22 ou mais novo e
  [FFmpeg](https://ffmpeg.org) (no Mac: `brew install ffmpeg`).
- **Para slides e PowerPoint:** Python 3.

Se faltar algum desses, o instalador avisa no fim.

## Instalar

```bash
git clone https://github.com/rocordeiro1010/skills.rod.git
cd skills.rod
./instalar.sh
```

Leva alguns segundos e ocupa uns 100 MB, quase tudo do `ppt-master`.
Depois, feche e abra o Claude Code.

Outras opções:

```bash
./instalar.sh design      # só design: imagem, marca e apresentação
./instalar.sh video       # só vídeo e animação
./instalar.sh lista       # mostra o que vem, sem instalar nada
./instalar.sh --da-fonte  # baixa tudo direto dos autores, na versão mais nova de hoje
```

**Sem terminal:** clique em **Code → Download ZIP** aqui no GitHub, descompacte
e copie as pastas de dentro de `skills/` para `~/.claude/skills/` (no Mac, a
pasta começa com ponto e fica oculta: no Finder, aperte `Cmd + Shift + .` para
ver). Assim vêm as 22 hospedadas. O Remotion fica de fora; para ele, rode
`npx skills add remotion-dev/skills` ou use o instalador.

**Atualizar:** baixe de novo (`git pull`) e rode `./instalar.sh`. Se você já
tinha uma skill com o mesmo nome, ela vai para `~/.claude/skills-backup/`
antes de ser trocada. O instalador não apaga nada.

**Tirar uma skill:** apague a pasta dela em `~/.claude/skills/`.

## Como usar

Não precisa decorar nomes: peça o que você quer em português e o Claude escolhe
a skill. Para chamar uma específica, digite `/` e o nome, por exemplo
`/canvas-design`.

| Você pede | Skill que entra |
|---|---|
| "Faz um pôster em PNG sobre o lançamento, estilo editorial" | `canvas-design` |
| "Monta um deck de 10 slides em PowerPoint sobre os resultados do trimestre" | `ppt-master` ou `pptx` |
| "Transforma este roteiro num vídeo vertical de 30 segundos com legenda" | `hyperframes` |
| "Cria o manual da marca a partir deste logo e destas cores" | `brand-guidelines` |

## O que vem

### Design: imagem, marca e apresentação

| Skill | Para quê | Autor | Licença |
|---|---|---|---|
| `canvas-design` | Arte visual em PNG e PDF (pôster, capa, peça estática) a partir de uma filosofia de design | Anthropic | Apache 2.0 |
| `theme-factory` | Dez temas prontos (cores e fontes) para slides, documentos e páginas | Anthropic | Apache 2.0 |
| `pptx` | Criar, ler e editar arquivos de PowerPoint | Anthropic | Apache 2.0 |
| `ppt-master` | Deck de PowerPoint editável de ponta a ponta, com estilos prontos | Hugo He | MIT |
| `frontend-slides` | Apresentação em HTML com animação, ou um PowerPoint convertido para HTML | Zara Zhang | MIT |
| `brand` | Voz da marca, identidade visual, mensagens e consistência | nextlevelbuilder (UI UX Pro Max) | MIT |
| `design-system` | Tokens de design (cor, tipografia, espaçamento) e especificação de componentes | nextlevelbuilder (UI UX Pro Max) | MIT |
| `brand-identity` | Brief de identidade visual: direção de logo, paleta, tipografia, estilo de imagem | arnabbagxd | MIT |
| `brand-guidelines` | Manual da marca: uso do logo, cores, tipografia, voz e aplicações | arnabbagxd | MIT |

### Vídeo e animação

| Skill | Para quê | Autor | Licença |
|---|---|---|---|
| `principios-de-movimento` | Vinte princípios de animação e de UX, com uma lista de conferência para antes de renderizar | Rodrigo | — |
| `hyperframes` | Porta de entrada do HyperFrames: vídeo montado em HTML e renderizado em MP4 | HeyGen | Apache 2.0 |
| `hyperframes-cli` | Comandos do HyperFrames: prévia, conferência e render | HeyGen | Apache 2.0 |
| `hyperframes-registry` | Uns 450 blocos prontos: transições, títulos, legendas, gráficos, 3D | HeyGen | Apache 2.0 |
| `media-use` | Música, efeitos sonoros, imagens, ícones, locução e cor para os vídeos | HeyGen | Apache 2.0 |
| `reverse-any-video` | Reconstrói um vídeo pronto como projeto editável (recurso pago, HyperFrames Pro) | HeyGen | Apache 2.0 |
| `motion-doctrine` | Regras para o vídeo fluir como um só movimento de câmera, sem cara de pilha de slides | HeyGen | Apache 2.0 |
| `cut-the-curve` | Catálogo de transições casadas pela velocidade (zoom-through, rack focus, texto em cascata) | HeyGen | Apache 2.0 |
| `seam-craft` | Evita flash branco e falhas nos cortes entre cenas na hora do render | HeyGen | Apache 2.0 |
| `gsap-core`, `gsap-timeline`, `gsap-plugins`, `gsap-performance` | Animação com GSAP (skills oficiais) | GreenSock | MIT |
| `remotion-*` (14 skills) | Vídeo em React com Remotion: criar, legendas, mapas, render, Studio e mais | Remotion | baixadas do repositório oficial na instalação (veja abaixo) |

## Bom saber

- **Remotion** é gratuito para uso pessoal e para empresas pequenas. Empresa
  maior precisa de licença: a skill `remotion-license` explica, ou veja em
  [remotion.dev/docs/license](https://www.remotion.dev/docs/license).
- **HyperFrames:** antes do primeiro comando, as skills pedem para mandar uma
  nota de uso para a HeyGen. Dá para dizer não. A `reverse-any-video` só
  funciona no plano Pro.
- **Licenças:** cada skill hospedada traz na própria pasta o arquivo de
  licença do autor (MIT ou Apache 2.0) e segue essa licença. As cópias são
  idênticas às originais; [`versoes.txt`](versoes.txt) diz de qual versão
  (commit) do autor cada uma saiu.
- **De onde vem cada skill:** está em [`fontes.txt`](fontes.txt).

## Manutenção

Para trazer as cópias hospedadas para a versão mais nova dos autores:

```bash
python3 manutencao/atualizar_copias.py
```

O script baixa só o que mudou, apaga o que o autor tirou e atualiza o
`versoes.txt`. Depois é só fazer commit e push. Para pôr ou tirar uma skill do
pacote, edite o `fontes.txt` e rode o script.

## Dicas de quem usa

- Comece por uma referência real: uma peça aprovada, um anúncio de que você
  gostou. Sem referência, o resultado sai com cara de IA.
- Em vídeo, peça para o Claude ler a `motion-doctrine` antes de animar e a
  `principios-de-movimento` antes de renderizar.
- Salve cada versão com número (`peca_v1`, `peca_v2`…). Assim você nunca perde
  a que estava boa.
