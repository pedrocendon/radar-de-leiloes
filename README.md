# Radar de Leilões

Programa para Windows que reúne anúncios de imóveis em leilão, acompanha alterações e organiza favoritos. Versão atual: **0.8.6**.

## Apresentação em vídeo

Veja em **37 segundos** como montar uma busca, salvar imóveis nos favoritos e acompanhar mudanças nos leilões. A demonstração usa anúncios fictícios, com narração e legendas em português.

https://github.com/user-attachments/assets/1909d05a-0a5f-4eca-b6f0-c873f2b980fd

**[Baixar o Radar para Windows (.exe)](https://github.com/pedrocendon/radar-de-leiloes/releases/download/v0.8.6/Instalar-Radar-de-Leiloes-0.8.6-Windows.exe)**

### Apresentação completa

Conheça o **Radar 0.8.5** em cerca de **3 minutos e 20 segundos**, com narração e legendas em português. A apresentação mostra a busca, a planilha, os favoritos e os avisos de novos imóveis, queda de preço, mudança de data, suspensão e cancelamento. Veja também como agendar consultas, iniciar com o Windows e receber atualizações pelo programa.

https://github.com/user-attachments/assets/cc293606-4032-4a14-be34-93bd9d7b418a

*Apresentação atualizada em 19 de outubro de 2026, com telas da versão 0.8.5, dados fictícios e narração sintética. Os eventos dos avisos foram simulados para demonstrar o funcionamento.*

[Ver as capturas por funcionalidade](#telas-do-radar)

## Versão web para várias contas

O Radar também tem uma primeira versão web com login por convite, dados separados por conta, favoritos, avisos no painel, buscas agendadas no servidor e download de Excel/CSV. [Instalação, uso e hospedagem](docs/WEB.md). Para teste local no Windows, abra `INICIAR-WEB.cmd` e depois `CRIAR-CONVITE-WEB.cmd` (requer Python). O pacote não inclui contas ou dados de usuários.

A hospedagem pública ainda precisa ser configurada. A versão web usa seu próprio armazenamento; não importa automaticamente os dados do programa Windows. [Validação e limites](docs/VALIDACAO-WEB.md).

## Baixar e instalar no Windows

**[Baixar instalador do Radar 0.8.6 (.exe)](https://github.com/pedrocendon/radar-de-leiloes/releases/download/v0.8.6/Instalar-Radar-de-Leiloes-0.8.6-Windows.exe)**

Compatível com **Windows 10 e 11 de 64 bits**. Abra o arquivo baixado, siga o assistente e mantenha marcada a opção de criar o ícone na área de trabalho. Não é necessário instalar Python, Node.js ou Codex.

Se já usa o Radar, encerre-o pelo ícone perto do relógio antes de atualizar. Os dados locais são mantidos. Internet é necessária para as consultas e para instalar o Microsoft WebView2 quando ele ainda não estiver disponível.

[Ver a versão e o guia de instalação](https://github.com/pedrocendon/radar-de-leiloes/releases/tag/v0.8.6). O download é público. Os arquivos “Source code” são destinados ao desenvolvimento; para instalar, escolha o arquivo **.exe**.

## Para quem usa o programa

O instalador abre o Radar em uma janela própria, cria o atalho na área de trabalho e mantém um ícone perto do relógio. A seção **Minha busca** configura os filtros; **Favoritos** reúne os anúncios selecionados. A planilha Excel é atualizada ao concluir uma busca.

Consulte o [guia de uso](docs/COMO-USAR.txt). Na versão 0.8, use **Atualizações → Atualizar e reiniciar** para receber as próximas versões pelo programa. Quem usa a versão 0.7 ou anterior precisa instalar a 0.8 uma única vez. [Como funciona a atualização](docs/ATUALIZACOES.md).

## Recursos

- Avisos quando a data ou o horário de um favorito muda e quando o leilão é identificado como suspenso ou cancelado.

- Avisos de queda de preço dos favoritos e lembretes de leilão com antecedência de 1, 3 ou 7 dias.

- Avisos no Windows para novos imóveis que atendem aos filtros, mesmo com a janela fechada; histórico em **Avisos**. [Como configurar](docs/NOTIFICACOES.md).

- Inicialização opcional com o Windows, em segundo plano, controlada em Configurações.

- Aviso automático de novas versões, download pelo programa, cópia de segurança e instalação com reinício do Radar.

- Busca manual e repetição a cada 1, 6, 12 ou 24 horas enquanto o programa estiver aberto.
- Filtros de cidade, UF, tipo, preço, desconto e data; valores em reais e sugestões de cidades e estados.
- Favoritos persistentes, com pesquisa própria e acesso aos detalhes.
- Histórico de alterações de preço, datas e situação, com preservação dos dados após falhas de consulta.
- Separação entre imóveis, anúncios, leilões e suas etapas; possíveis duplicidades são sinalizadas.
- Excel, CSV e JSON; valores calculados são diferenciados das informações da fonte.

### Telas do Radar

Abra o recurso que você quer ver. As capturas mostram a versão 0.8.5 com imóveis e avisos fictícios.

<details>
<summary>Painel de imóveis e planilha Excel</summary>

Em **Imóveis acompanhados**, use **Buscar novidades** para consultar os sites e **Abrir planilha** para ver os resultados no Excel.

![Painel do Radar com imóveis acompanhados e os botões Buscar novidades e Abrir planilha](docs/imagens/painel.png)

</details>

<details>
<summary>Filtros e sugestões de cidades</summary>

Em **Minha busca**, defina a localização, o tipo de imóvel, o valor do lance, o desconto e as datas. Ao digitar uma cidade, o Radar mostra sugestões.

![Tela Minha busca com filtros de localização, tipo de imóvel, valores em reais, desconto e datas](docs/imagens/minha-busca.png)

![Sugestões de cidades de São Paulo ao digitar no campo Cidades](docs/imagens/sugestoes-de-cidades.png)

</details>

<details>
<summary>Detalhes do imóvel e etapas do leilão</summary>

Em **Ver detalhes**, confira avaliação, ocupação, lance e data de cada etapa, além dos links fornecidos pela fonte.

![Detalhes de um imóvel de demonstração, com avaliação, ocupação e etapas do leilão](docs/imagens/detalhes-do-imovel.png)

</details>

<details>
<summary>Favoritos</summary>

Use **Favoritar** nos anúncios que quer acompanhar. Seus imóveis salvos ficam na aba **Favoritos**.

![Aba Favoritos com campo de pesquisa e dois anúncios salvos](docs/imagens/favoritos.png)

</details>

<details>
<summary>Avisos de novos imóveis no Windows</summary>

Em **Configurações**, ative os avisos de imóveis que atendem à sua busca. O botão **Enviar aviso de teste** ajuda a conferir se a notificação chega no Windows. [Como configurar](docs/NOTIFICACOES.md)

![Configurações com a opção de avisar sobre novos imóveis e o botão Enviar aviso de teste](docs/imagens/configurar-avisos.png)

</details>

<details>
<summary>Avisos de queda de preço, mudança de data e suspensão</summary>

Em **Avisos**, confira o motivo de cada notificação. Quando o Radar identifica uma mudança, o histórico mostra os valores ou datas registrados.

![Histórico de avisos com um leilão suspenso e uma alteração de data](docs/imagens/avisos.png)

![Aviso de favorito cujo lance caiu de R$ 480.000,00 para R$ 430.000,00](docs/imagens/queda-de-preco.png)

</details>

<details>
<summary>Busca automática</summary>

Na parte inferior de **Minha busca**, escolha o intervalo, marque **Ativar busca automática** e clique em **Salvar repetição**.

![Configuração de busca automática com repetição a cada seis horas](docs/imagens/busca-automatica.png)

</details>

<details>
<summary>Inicialização com o Windows e execução em segundo plano</summary>

Em **Configurações**, marque **Iniciar o Radar automaticamente com o Windows** para que ele fique disponível perto do relógio ao entrar na sua conta.

![Configurações de inicialização com o Windows e de buscas em segundo plano](docs/imagens/iniciar-com-windows.png)

</details>

<details>
<summary>Atualizações pelo Radar</summary>

Em **Atualizações**, confira a versão instalada e use **Verificar agora** para buscar uma versão nova.

![Tela Atualizações do Radar com a versão instalada e o botão Verificar agora](docs/imagens/atualizacoes.png)

</details>

## Fontes e limites

| Fonte | Implementação atual |
| --- | --- |
| Mega Leilões | Consulta de páginas públicas |
| Saraiva Leilões | Páginas e dados públicos incorporados ao HTML |
| Zuk | Consulta parcial de campos reconhecidos |
| Top / Pizzolatti e Krobel | Importação assistida de texto copiado do site |
| Superbid | Consulta automática indisponível |

As consultas respeitam as restrições implementadas para cada fonte. Não há contorno de CAPTCHA, login ou bloqueios. Uma consulta que falha não significa ausência de imóveis. Os catálogos iniciais e os limites de paginação cobrem uma amostra, não todos os imóveis do país. Filtrar uma cidade não amplia o catálogo da fonte.

Os conectores podem precisar de atualização quando os sites mudarem. Confira disponibilidade, datas e edital no site do leiloeiro. O computador precisa estar ligado, sem suspensão e com internet para consultar os sites. Em **Configurações**, ative **Iniciar o Radar automaticamente com o Windows** para abrir em segundo plano ao entrar na sua conta.

## Executar a partir do código

Requisitos: Python 3.12 ou superior, necessário para as proteções do SQLite. O instalador Windows já inclui seu próprio Python. Para desenvolvimento:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip --isolated --disable-pip-version-check install --only-binary=:all: --index-url https://pypi.org/simple pip==26.2
.\.venv\Scripts\python.exe -m pip --isolated install --only-binary=:all: --index-url https://pypi.org/simple -r requirements-dev.txt
.\.venv\Scripts\python.exe -m Runs
```

Esse comando abre a interface no navegador local. `python run.py` também funciona como atalho. A **janela própria do Windows** é incluída na versão compilada, conforme [instruções de compilação](docs/BUILD.md). A exportação padrão deste comando usa XlsxWriter e não exige Codex ou Node.js.

Outros comandos:

```powershell
python -m Runs --prepare
python -m Runs --once
python -m Runs --export
```

`--prepare` cria `config.json` e `references.json` vazios de preferências pessoais, sem substituir arquivos existentes. Edite `config.json` para configurar fontes adicionais compatíveis ou implemente um novo leitor em `collectors.py`.

## Testes

```powershell
python -m Runs --prepare
python -m unittest test_monitor test_interface test_portable_excel test_security -v
python -m unittest Runs.test_runs Notifications.test_notifications Notifications.test_favorite_notifications Notifications.test_favorite_changes -v
node test_price.cjs
node test_locations.cjs
```

Node.js 18 ou superior é necessário somente para os testes JavaScript. O módulo `test_xlsx.py` também contém testes do gerador legado baseado em `@oai/artifact-tool`, que requer seu ambiente específico; `test_portable_excel.py` verifica o gerador distribuído com o programa. Os testes comuns utilizam anúncios fictícios e não consultam sites reais.

## Organização

| Arquivo ou pasta | Responsabilidade |
| --- | --- |
| `collectors.py` | Consulta e interpretação de fontes |
| `engine.py` | SQLite, filtros, favoritos, histórico e consolidação |
| `friendly_ui.py` e `ui/` | Serviço local e interface |
| `Notifications/` | Avisos de imóveis e favoritos, com os testes correspondentes |
| `Runs/` | Comandos de execução, controle de consultas simultâneas e testes |
| `portable_excel.py` | Planilha distribuída com o programa |
| `distribution/` | Janela Windows, ícone e instalador |
| `config.example.json` | Configuração inicial sem preferências pessoais |

## Dados locais

Este repositório contém o código, os testes e as configurações de exemplo. Planilhas pessoais, bancos de dados, favoritos, relatórios de análise, configurações em uso e sessões de acesso ficam fora do Git.

Na instalação Windows, os dados ficam em `%LOCALAPPDATA%\RadarLeiloes`. No desenvolvimento, ficam nas pastas `data/` e `exports/`, ignoradas pelo Git. Faça backup da pasta de dados com o programa encerrado. Antes de compartilhar logs, retire links privados e informações pessoais.

## Segurança

Consulte a [revisão de segurança](docs/SEGURANCA-2026-10-19.md) e as [orientações de segurança](SECURITY.md). A versão 0.8.5 atualiza o SQLite e reforça a sessão local e as conexões ao banco. O instalador foi examinado pelo Microsoft Defender sem ameaças detectadas. Ele ainda não possui assinatura digital do desenvolvedor. A revisão tem escopo limitado e não garante ausência de vulnerabilidades.

## Dependências e licenciamento

Python, XlsxWriter, Microsoft WebView2, Pillow e Inno Setup mantêm seus próprios termos. As licenças dos componentes distribuídos acompanham o instalador. As sugestões de municípios usam dados públicos do IBGE. Consulte [componentes](docs/COMPONENTES.md).

Uma licença de código aberto para este projeto ainda não foi definida pelo proprietário.
