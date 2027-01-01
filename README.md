<h1 align="center">Zeno (Gestão Ativa)</h1>

<p align="center">
  <img src="docs/readme/abertura.svg" width="100%" alt="Seu extrato, às claras. O gato Zeno abre o olho e um facho verde percorre cinco linhas cinzentas de extrato. Cada uma ganha nome, categoria e cor: entrada em verde, gasto em coral, conta em ciano, reserva em dourado e patrimônio em roxo.">
</p>

<p align="center">
  <a href="#telas"><img src="docs/readme/nav-telas.svg" width="150" alt="Telas"></a>
  <a href="#leitura"><img src="docs/readme/nav-leitura.svg" width="150" alt="Leitura"></a>
  <a href="#planos"><img src="docs/readme/nav-planos.svg" width="150" alt="Planos"></a>
  <a href="#stack"><img src="docs/readme/nav-stack.svg" width="150" alt="Stack"></a>
</p>

O Zeno lê o extrato que você exporta do banco e separa cada lançamento por categoria. No Premium, ele também planeja o mês, acompanha o patrimônio e responde perguntas sobre os seus números. Ele trabalha com o arquivo e não pede a senha do banco.

> [!NOTE]
> Este repositório é uma vitrine: tem textos e imagens, não o aplicativo. O código do produto é privado. Todas as telas usam contas de demonstração.

## Telas

### Transações

Cada linha do extrato vira um lançamento com categoria, conta, data e valor. Dá para buscar, filtrar por tipo, categoria e período, e exportar em CSV.

<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="docs/readme/transacoes-celular-parada.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/readme/transacoes-parada.webp">
  <source media="(max-width: 600px)" srcset="docs/readme/transacoes-celular.webp">
  <img src="docs/readme/transacoes.webp" width="100%" alt="Tela Transações do Premium. Uma faixa verde desce e revela os totais do período, a lista de lançamentos com categorias coloridas e as categorias mais movimentadas.">
</picture>

<sub>Tela real. O efeito de luz foi acrescentado para este README.</sub>

### Visão geral

O mês em uma tela: saldo disponível, entradas, gastos, fluxo por dia, maior categoria e um insight do Zeno sobre o período.

<picture>
  <source media="(max-width: 600px)" srcset="docs/readme/visao-geral-celular.webp">
  <img src="docs/readme/visao-geral.webp" width="100%" alt="Tela Visão geral do Premium com saldo disponível de R$ 2.759,77, gráfico de fluxo financeiro, transações recentes e Contas como maior categoria, com 48% dos gastos.">
</picture>

### Zeno

Você pergunta em português ou informa um lançamento. A resposta mostra quantas movimentações entraram na conta.

<picture>
  <source media="(max-width: 600px)" srcset="docs/readme/zeno-celular.webp">
  <img src="docs/readme/zeno.webp" width="100%" alt="Conversa com o Zeno. À pergunta sobre gastos com mercado, ele responde R$ 1.691,43 em 5 movimentações, com base em 29 movimentações analisadas em dezembro de 2026.">
</picture>

### Planejamento e Patrimônio

O Planejamento lista os próximos compromissos e compara previsto com realizado. O Patrimônio soma ativos, desconta dívidas e calcula a saúde patrimonial.

<p align="center">
  <img src="docs/readme/planejamento.webp" width="410" alt="Recorte do Planejamento: próximos compromissos, com cartão de crédito de R$ 940,00 pendente e reserva de R$ 400,00 para viagem de férias prevista.">
  <img src="docs/readme/patrimonio.webp" width="410" alt="Recorte do Patrimônio: saúde patrimonial em 78%, classificada como saudável, com notas de liquidez, dívida sobre ativos, reserva e dívida sobre renda.">
</p>

## Leitura

### 1. Importar

<img src="docs/readme/importar.svg" width="100%" alt="Arquivos PDF, CSV e OFX atravessam uma fresta de luz e saem como linhas com nome, cor e valor.">

Extratos em PDF são lidos de sete bancos: Nubank, Itaú, Bradesco, Santander, Banco do Brasil, Caixa e Inter. Para os demais, use OFX ou CSV.

### 2. Categorizar

<img src="docs/readme/categorizar.svg" width="100%" alt="Mapa de áreas proporcional aos gastos do mês: Contas com 50%, Mercado com 28%, depois Transporte, Restaurantes, Saúde e mais três categorias.">

O banco escreve `CPA DEB VISA IFD*PEDIDO`. O Zeno mostra iFood Pedido, em Restaurantes. No mapa, a área de cada bloco é proporcional ao gasto.

### 3. Perguntar

<img src="docs/readme/perguntar.svg" width="100%" alt="De 29 movimentações, 5 de mercado acendem e somam R$ 1.691,43.">

Os valores vêm dos lançamentos da conta. Quando disponível, o modelo de linguagem ajuda a redigir a resposta. [Veja como](#como-o-assistente-responde).

### 4. Planejar

<img src="docs/readme/planejar.svg" width="100%" alt="Anel em forma de íris divide R$ 9.650,00 de entradas: contas fixas 3.526,09, gastos variáveis 3.364,14, reservas 800,00 e disponível 1.959,77.">

As entradas do mês são divididas entre contas fixas, gastos variáveis e reservas. O que sobra é o disponível.

## Planos

| | Free | Premium |
|---|---|---|
| **Preço** | R$ 0 | R$ 19,90 por mês |
| **Extratos** | Até 5 por mês | Ilimitados, conforme o plano |
| **Lançamentos manuais** | Até 50 por mês | Incluídos |
| **Categorias automáticas** | Sim | Sim |
| **Dashboard** | Essencial | Completo |
| **Planejamento** | Não | Previsto e realizado |
| **Patrimônio** | Não | Sim |
| **Assistente Zeno** | Não | Sim |

O menu do Premium traz ainda Metas, Hábitos e Agenda.

<details>
<summary>Ver o dashboard do Free</summary>
<br>
<img src="docs/readme/free-dashboard.webp" width="100%" alt="Dashboard do plano Free com entradas de R$ 54.414,30, gastos de R$ 41.690,04, saldo do período, ritmo de gastos e categorias principais.">
</details>

## Landing page

<img src="docs/readme/landing-abertura.webp" width="100%" alt="Abertura da landing page: a palavra ZENO em letras verdes tridimensionais, um extrato de papel à frente e o título Seu dinheiro, finalmente legível.">

O extrato em papel acompanha a página: primeiro cru, depois reescrito por categoria.

<img src="docs/readme/landing-leitura.webp" width="100%" alt="Trecho da landing page com o título O Zeno lê linha por linha e o extrato reorganizado em Contas, Mercado, Transporte, Restaurantes e Saúde.">

## Como o assistente responde

Perguntas comuns são resolvidas por regras. Quando elas não bastam, entra o Claude, pela API da Anthropic, com chamada de função.

```mermaid
flowchart LR
  Q([Pergunta]) --> R{Regras<br>resolvem?}
  R -->|sim| A([Resposta])
  R -->|não| M[Claude]
  M -->|pede uma consulta| T[5 ferramentas<br>somente leitura]
  T -->|SQL| D[(PostgreSQL)]
  T -->|números prontos| M
  M --> A
```

- **O modelo não faz conta.** Os totais saem de consultas ao banco. Ele escolhe a consulta e escreve a frase.
- **O modelo não altera nada.** As ferramentas só leem: meses disponíveis, resumo do mês, gastos por categoria, maiores despesas e despesas recorrentes.
- **O modelo não escolhe a conta.** O dono dos dados vem da sessão autenticada, nunca do texto da conversa.
- **O extrato não vai no prompt.** Ele recebe totais, categorias e, só quando a pergunta pede, a descrição de alguns lançamentos.
- **Descrição de lançamento é tratada como dado.** Quem envia um Pix escolhe o texto dele, e ali pode haver uma ordem para o modelo. Por isso o texto é limpo, encurtado e marcado como conteúdo de terceiros.
- **O custo tem teto.** Há limite de consultas, de tamanho da resposta e de tempo por pergunta.

A avaliação mede acerto numérico, valores inventados e resistência a prompt injection. Ela está pronta, mas ainda não foi rodada com o modelo real, então não há resultados para mostrar.

## Stack

```mermaid
flowchart TB
  U([Você]) --> N[Next.js<br>Free e Premium]
  N -->|proxy /api| F[FastAPI]
  F --> P[Leitura e<br>categorização]
  P --> D[(PostgreSQL)]
  F <--> S[Stripe]
```

| Camada | Tecnologias |
|---|---|
| Interface | Next.js 16, React 19, TypeScript 5, Recharts, Framer Motion |
| API | Python, FastAPI, Uvicorn, slowapi |
| Leitura de extratos | pdfplumber, pandas, thefuzz |
| Dados | PostgreSQL |
| Assistente | Claude (API da Anthropic) |
| Assinaturas | Stripe |
| Hospedagem | Netlify no frontend, Render no backend |

<details>
<summary>O que tem neste repositório</summary>
<br>

| Pasta | Conteúdo |
|---|---|
| `docs/readme/` | Artes e telas usadas nesta página |
| `design/readme/` | Script que gera as artes, fontes livres e telas de origem |
| `assets/` | Telas da versão anterior do produto |

</details>

## Próximos passos

- App mobile em React Native e Expo, em desenvolvimento.
- Mais cobertura na importação e na revisão de extratos.

## Licença

Uso restrito. Os textos e as imagens deste repositório podem ser usados apenas para apresentação, portfólio e referência do projeto. O código-fonte do produto é privado e não está incluído aqui. As fontes em `design/readme/fonts/` seguem a SIL Open Font License.

Feito por [BeiruthDEV](https://github.com/BeiruthDEV). Encontrou um erro ou tem uma sugestão? [Abra uma issue](https://github.com/BeiruthDEV/gestao-ativa-demo/issues).

<p align="center">
  <img src="docs/readme/rodape.svg" width="100%" alt="Mês lido. Pode apagar a luz. O gato Zeno fecha o olho e o facho verde some.">
</p>
