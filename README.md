# IBM watsonx Orchestrate ADK — Núclea | Hands-on 45 min

## Objetivo
Gerenciar ambientes, importar ferramentas Python e agentes YAML, testar, avaliar, publicar, atualizar e exportar artefatos SaaS. O cenário consulta protocolos fictícios; não acessa sistemas reais.

## 0. Pré-requisitos (antes da aula, fora dos 45 min)
- Computador com Python compatível com a versão do ADK escolhida pelo instrutor, terminal, editor e navegador. Verifique os requisitos da release em https://github.com/IBM/ibm-watsonx-orchestrate-adk/releases.
- Acesso ao tenant Standard não produtivo autorizado da Núclea; permissões para listar, importar, atualizar, publicar, exportar e testar os próprios artefatos.
- URL da instância de API e API key pessoal: no WxO, consulte Settings > API details (a interface pode variar). Não use a URL do portal como URL da API. Não compartilhe chaves.
- Modelo LLM habilitado no tenant e informado pelo instrutor.
- Para avaliação, instalar o extra AgentOps e validar antecipadamente autenticação, dependências e configuração de modelos avaliadores eventualmente exigida pela versão. O instrutor deve executar uma avaliação completa antes da aula e guardar resultados de exemplo sem segredos.

### Instalação (somente se ainda não estiver pronta)
```bash
python --version
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell (alternativa): .venv\Scripts\Activate.ps1
python -m pip install "ibm-watsonx-orchestrate[agentops]"
orchestrate --version
orchestrate --help
orchestrate evaluations quick-eval --help
```
Em turma, use a mesma versão homologada pelo instrutor; não atualize indiscriminadamente no dia. Docker/Developer Edition não são necessários para o caminho SaaS.

### Preparar os arquivos
Baixe o pacote de arquivos do aluno pelo botão no topo do site. Descompacte o ZIP e abra um terminal na pasta que contém este README. Em tenant compartilhado, escolha um sufixo único (ex.: a07) e substitua **todas** as ocorrências de `nuclea_lab_assistente_solicitacoes` e `consultar_status_solicitacao` nos arquivos YAML, Python, JSON de avaliação, testes e comandos abaixo. Use apenas letras, números e underscore. Não importe nomes de colegas. Se cada aluno tiver tenant isolado, os nomes originais podem ser mantidos.

## 1. Environment — 00–05 min
O ambiente é um perfil local de conexão do ADK: alias, URL da instância e mecanismo de autenticação. Não cria um tenant. A CLI envia operações ao ambiente ativo; Draft e Live são estados de publicação do agente dentro de um tenant, não ambientes ADK.

| Tipo | Uso |
|---|---|
| mcsp | SaaS AWS/MCSP; use o tipo indicado pelo administrador |
| mcsp_v1 / mcsp_v2 | Versões explícitas do mecanismo MCSP, quando necessárias |
| ibm_iam | SaaS IBM Cloud com IBM IAM |
| cpd | Cloud Pak for Data |

```bash
orchestrate env --help
orchestrate env list
# Somente se o perfil ainda não existir; substitua a URL:
orchestrate env add -n nuclea-lab -u URL_DA_INSTANCIA --type mcsp
orchestrate env activate nuclea-lab
orchestrate env list
orchestrate agents list
```
Informe a chave quando solicitada; se já conectado, use o alias existente. Confirme que a URL corresponde ao tenant não produtivo antes de escrever. `env remove --name nuclea-lab` remove o perfil local, não o tenant; apenas referência, não execute agora. `env activate` alterna o destino e pode renovar autenticação. Não confunda a API key do WxO com uma chave de provedor LLM. Não force MCSP v1/v2 nem desabilite TLS para contornar erros.

### Checkpoint 01 — Mesmo tenant
1. Abra o WxO não produtivo no navegador e faça login.
2. Acesse **Build agents and tools** e identifique um agente existente.
3. Compare com `orchestrate agents list` e confirme o endpoint da instância. A lista pode variar conforme permissões.

**Resultado esperado:** CLI e interface apontam para o mesmo tenant autorizado.

## 2. Explorar CLI — 05–08 min
```bash
orchestrate agents --help
orchestrate tools --help
orchestrate agents list -v
orchestrate tools list -v
orchestrate models list
orchestrate connections list
orchestrate toolkits list
orchestrate knowledge-bases list
```
Identifique os grupos e a diferença entre agente, ferramenta, modelo, conexão, toolkit e base de conhecimento. Se um grupo não for suportado, anote e prossiga.

## 3. Tool Python — 08–14 min
Abra `tools/consultar_status.py`: decorator @tool, assinatura tipada, docstring, base fictícia, retorno estruturado e tratamento de protocolo inexistente. A função implementa a lógica determinística; o LLM não decide o status.
```bash
orchestrate tools import -k python -f tools/consultar_status.py
orchestrate tools list -v
```
Confirme o nome da função na listagem.

### Checkpoint 02 — Tool no WxO
Na interface, acesse **Build agents and tools**. Se houver um catálogo de tools locais, pesquise pelo nome importado. Caso contrário, abra um agente temporário próprio, entre em **Toolset > Add tool > Add from local instance** e pesquise `consultar_status_solicitacao` (com seu sufixo). Não altere agentes de terceiros; não é necessário associar a ferramenta nesse momento. Se precisar criar um agente temporário, remova-o ao final. Os rótulos podem variar por versão.

**Resultado esperado:** a tool aparece no catálogo da instância. Se não aparecer, atualize a página, confira o tenant e o nome.

## 4. Agente YAML — 14–20 min
Abra `agents/assistente_solicitacoes.yaml`. Substitua MODELO_HABILITADO_NO_TENANT pelo ID exato do modelo. Examine spec_version, kind, name, instructions, llm, style, tools e collaborators.
```bash
orchestrate agents import -f agents/assistente_solicitacoes.yaml
orchestrate agents list -v
```
### Checkpoint 03 — Agente no WxO
Volte a **Build agents and tools**, atualize a página, procure seu agente e abra-o. Compare `name` e `description` com o perfil, `instructions` com Behavior/Instructions, `llm` com o modelo e `tools` com Toolset. Algumas propriedades podem não estar expostas na interface.

**Resultado esperado:** agente em Draft com a tool associada automaticamente, sem configuração manual. `agents create --help` mostra a alternativa de criação pela CLI; não crie outro agente durante a aula.

## 5. Testar e publicar — 20–27 min
### Checkpoint 04 — Preview Chat
No Agent Builder, abra o Preview Chat e teste em Draft:
| Pergunta | Resultado esperado |
|---|---|
| Qual o status de NUC-1001? | Em análise, 12/12/2026 |
| Consulte NUC-1002 | Concluída |
| Consulte NUC-9999 | Não encontrado |
| Quero acompanhar minha solicitação | Solicita protocolo |
Confira a chamada da tool no detalhe de execução, quando disponível. Publique somente o agente próprio, no tenant autorizado:
```bash
orchestrate agents deploy -n nuclea_lab_assistente_solicitacoes
orchestrate chat ask -n nuclea_lab_assistente_solicitacoes "Qual o status de NUC-1001?"
```
### Checkpoint 05 — Live
Retorne ao Agent Builder, atualize a página e confira o estado publicado. Na experiência de chat, localize seu agente, se autorizado, e repita a consulta. Draft e Live são estados dentro do mesmo tenant; publicar não significa promover para produção.

Se chat ask não funcionar no SaaS, use o Web Chat/Agent Builder e registre a limitação. Não confunda uma resposta correta com evidência de chamada da tool.

## 6. Evaluations — 27–35 min
Teste manual verifica exemplos; avaliação automatizada permite repetir cenários e comparar resultados. Quick-eval é uma avaliação leve; evaluate usa referências estruturadas para uma análise mais ampla. Uma resposta plausível não garante a execução correta da ferramenta.

Abra `evaluation/datasets/NUC-1001.json` e `NUC-9999.json`. Os campos agent, story e starting_sentence definem alvo e interação; goals descreve a sequência esperada; goal_details descreve a chamada de tool, argumentos e resposta de referência. Quick-eval não garante comparação de todos os campos de referência.

Edite `evaluation/config.yaml`: substitua URL_DA_INSTANCIA, NOME_DO_ENV (alias exato ativo) e VERSAO_ADK (versão instalada, como string). O arquivo não contém API keys. A configuração pode variar por release; confirme o fluxo de autenticação e os requisitos do avaliador no ensaio prévio.
```bash
orchestrate evaluations --help
orchestrate evaluations quick-eval --help
orchestrate evaluations quick-eval -c evaluation/config.yaml -t tools/
```
Acompanhe os resultados em `evaluation/results/`. Veja chamadas bem-sucedidas, erros de parâmetros e possíveis respostas sem fundamento, conforme métricas disponíveis. Compare a execução com o resultado esperado dos dois protocolos. Se o framework exigir credenciais/configuração adicional, use o arquivo de ambiente privado homologado pelo instrutor com `--env-file` conforme documentação; nunca inclua segredos no ZIP.

**Plano B:** se a execução ultrapassar o tempo ou o tenant não suportar a configuração, o instrutor apresenta resultados reais obtidos no ensaio prévio, enquanto alunos analisam o dataset e os testes manuais. Não há resultado pré-executado incluído neste pacote. A avaliação completa `orchestrate evaluations evaluate -c evaluation/config.yaml` é exercício complementar, fora dos 45 min.

## 7. Atualizar e exportar — 35–42 min
Altere NUC-1003 no Python para `Em revisao` e acrescente ao YAML a instrução: Ao final, escreva "Obrigado por utilizar o atendimento Núclea." Preserve as instruções existentes. Reimporte e teste em Draft. Republicação é necessária para levar alterações de Draft a Live conforme o comportamento do tenant; confira também a versão da tool.
```bash
orchestrate tools import -k python -f tools/consultar_status.py
orchestrate agents import -f agents/assistente_solicitacoes.yaml
orchestrate agents export -n nuclea_lab_assistente_solicitacoes -k native -o exports/assistente_exportado.yaml --agent-only
orchestrate tools export -n consultar_status_solicitacao -o exports/consultar_status.zip
```
### Checkpoint 06 — Atualização no WxO
Atualize o Agent Builder e confira as instruções. No Preview Chat, consulte NUC-1003; verifique o novo status e a frase de encerramento. Se necessário, abra uma nova conversa. Compare Draft e Live sem presumir que a atualização foi publicada.

Compare a definição exportada com o YAML. A tool é exportada em ZIP; descompacte antes de reimportar o código. Agent-only não inclui todas as dependências. Para promoção entre tenants, valide modelo, conexões, credenciais, permissões e dependências. `agents copy --help` explica a alternativa de cópia entre ambientes; não execute contra produção.

## 8. Encerramento — 42–45 min
Confirme os arquivos exportados. Após a avaliação terminar, e somente se autorizado, retire o seu agente de Live e remova os seus recursos, na ordem:
```bash
orchestrate agents undeploy -n nuclea_lab_assistente_solicitacoes
orchestrate agents remove -n nuclea_lab_assistente_solicitacoes -k native
orchestrate tools remove -n consultar_status_solicitacao
```
Se uma avaliação ainda estiver executando, adie a limpeza até terminar. Não remova recursos compartilhados. Confira com agents list e tools list. Atualize o navegador e confirme que apenas os recursos próprios removidos deixaram de aparecer. Remova também o agente temporário, se criado.

## 9. Troubleshooting
- 401/403: conferir chave, tenant, perfil e autorização.
- Workspace not found: conferir tenancy, endpoint e versão; não assumir erro de YAML.
- Tool não encontrada: conferir importação e nomes únicos.
- Modelo indisponível: conferir models list e ID do YAML.
- Evaluation falha: conferir extra AgentOps, config, versão, acesso ao modelo avaliador e autenticação. Não tratar falha de infraestrutura como falha do agente.

## 10. Referências e comandos complementares (fora dos 45 min)
Consulte [APENDICE_CLI.md](APENDICE_CLI.md) para conhecer os demais grupos e comandos, com referência à documentação IBM. Não execute comandos destrutivos ou de configuração global durante a exploração.

- [Documentação ADK](https://developer.watson-orchestrate.ibm.com/)
- [Instalação e primeiro agente SaaS](https://developer.ibm.com/learningpaths/get-started-watsonx-orchestrate/develop-agents-adk/)
- [Evaluation workflows — IBM Developer](https://developer.ibm.com/learningpaths/watsonx-orchestrate-agentops/agent-evaluation-workflows/)
- [Exemplos oficiais de avaliação](https://github.com/IBM/ibm-watsonx-orchestrate-adk/tree/main/examples/evaluations)
- [Referência CLI IBM](https://github.com/IBM/ibm-watsonx-orchestrate-adk/blob/main/skills/wxo-builder/references/cli-reference.md)

**Validação:** roteiro e arquivos preparados a partir de referências públicas; não executados no tenant Núclea. A duração da avaliação é variável. O instrutor deve homologar versão, permissões e configuração antes da aula.
