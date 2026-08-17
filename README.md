# Diário do Mandato — Painel de Transparência da Câmara dos Deputados

Painel de consulta pública sobre deputados federais em exercício. Exibe perfil, gastos da cota parlamentar (CEAP), projetos de lei de autoria e como cada parlamentar votou nas últimas sessões do Plenário. Todos os dados são obtidos ao vivo da [API de Dados Abertos da Câmara dos Deputados](https://dadosabertos.camara.leg.br/api/v2).

A ferramenta é independente e não tem vínculo oficial com a Câmara dos Deputados.

## Funcionalidades

- **Lista de deputados** em exercício na legislatura atual, com busca por nome e filtros por partido e estado.
- **Perfil** com dados pessoais (nascimento, naturalidade, escolaridade, e-mail, gabinete) e estimativa de tempo de mandato calculada a partir das legislaturas em que o parlamentar esteve presente.
- **Gastos (CEAP)** — despesas registradas na Cota para Exercício da Atividade Parlamentar no ano corrente, com totalizador, agrupamento por tipo e detalhamento por fornecedor.
- **Projetos de lei** — proposições de autoria do deputado, com link para a tramitação completa no portal da Câmara.
- **Painel de votos** — placar das últimas votações nominais do Plenário (últimos 120 dias) e o voto individual do parlamentar em cada uma.

## Como executar

Requisitos: Python 3.7+ (usa apenas a biblioteca padrão, sem dependências externas).

```bash
python servidor-camara.py
```

Depois abra no navegador:

```
http://127.0.0.1:8000/
```

O painel é servido automaticamente na raiz. Pressione `Ctrl+C` no terminal para parar o servidor.

### Por que preciso do servidor?

Abrir o arquivo `camara-transparencia.html` diretamente no navegador (`file://`) faz com que o navegador bloqueie as requisições à API da Câmara por [CORS](https://developer.mozilla.org/pt-BR/docs/Web/HTTP/CORS). O `servidor-camara.py` resolve isso servindo a página e funcionando como um pequeno proxy para a API sob o caminho `/api/v2`.

## Arquivos

| Arquivo | Descrição |
| --- | --- |
| `servidor-camara.py` | Servidor HTTP local multithread que serve o painel e faz proxy da API da Câmara. |
| `camara-transparencia.html` | Painel web (HTML/CSS/JS, sem build) que consome a API e renderiza os dados. |

## Fontes e observações

- **Dados ao vivo**: API de Dados Abertos da Câmara dos Deputados (`dadosabertos.camara.leg.br/api/v2`).
- **Subsídio mensal**: valor de referência fixado pelo Decreto Legislativo 172/2022 (R$ 46.366,19 desde fev/2025). Não é fornecido pela API e **não inclui** verba de gabinete, auxílio-moradia ou diárias.
- **Tempo na política**: estimativa calculada a partir das legislaturas em que o parlamentar aparece registrado na Câmara (dados digitalizados a partir de 2003). Mandatos em outras casas (estadual, municipal, Senado) não entram na conta.
- **Painel de votos**: considera apenas votações nominais do Plenário dos últimos 120 dias. Votações de comissões e votações simbólicas (sem registro individual) não são exibidas.

## Licença

Projeto de uso livre para consulta pública. Os dados exibidos pertencem à Câmara dos Deputados.
