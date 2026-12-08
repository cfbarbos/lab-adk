# Apêndice — Mapa de comandos ADK

Referência de descoberta, não roteiro de execução. Prefixe cada comando com `orchestrate`. Use `orchestrate <grupo> --help` e `orchestrate <grupo> <comando> --help` para confirmar sintaxe. A referência IBM consultada declara validação em 2.15.x; versões posteriores podem acrescentar comandos. Operações administrativas exigem autorização.

| Grupo | Comandos adicionais / não executados no roteiro principal | Finalidade |
|---|---|---|
| env | remove; add/activate (explicados) | Perfis de conexão |
| agents | create, copy, discover, connect, ai-builder create/prompt-tune/autotune | Criar, promover, integrar A2A e otimizar agentes |
| tools | auto-discover, translation-export, translation-import; import com openapi, flow, langflow, requirements, app-id, safe | Integrações e workflows |
| toolkits | add, import, export, remove | MCP e conjuntos de ferramentas |
| connections | add, configure, set-credentials, set-identity-provider, import, export, remove | Autenticação de integrações |
| models | add, import, export, validate, remove; config list/default/denylist/reset/import/export/are-premier-models-enabled/enable-premier-models/disable-premier-models; policy add/remove/import/export | Modelos e políticas |
| knowledge-bases | import, export, status, remove | RAG |
| evaluations | evaluate, generate, analyze, record, validate-native, validate-external, red-teaming list/plan/run | Avaliação completa, geração, análise e segurança |
| observability | traces search, traces export | Traces |
| channels | list, list-channels, create, get, delete, import, export, webchat embed | Canais e chat incorporado |
| skills | list, import, update, get, export, remove, upload-script, upload-reference | Agent Skills |
| controls | list, list-types, get-type, create, update, remove, count, get-details, import, export | Controles de governança |
| chat | start, stop | Developer Edition |
| server | start, stop, reset, logs, purge, images prune, edit, eject, ssh, attach-docker, release-docker | Runtime local |
| settings | set-encoding, unset-encoding, observability langfuse get/configure/remove, docker host | Configurações locais e observabilidade |
| voice-configs | list, import, export, get, remove | Voz |
| phone | list, create, list-configs, get, delete, import, export, attach, detach, list-attachments, add-number, list-numbers, update-number, delete-number | Telefonia |
| partners | offering create, offering package | Empacotamento de ofertas |

## Links por domínio
- [CLI completa — seções env, agents, tools, toolkits, knowledge-bases, connections, models, server, chat, channels, evaluations, observability, skills e controls](https://github.com/IBM/ibm-watsonx-orchestrate-adk/blob/main/skills/wxo-builder/references/cli-reference.md)
- [Exemplos IBM — agentes, tools, integrações e avaliações](https://github.com/IBM/ibm-watsonx-orchestrate-adk/tree/main/examples)
- [IBM Developer — AgentOps](https://developer.ibm.com/learningpaths/watsonx-orchestrate-agentops/agent-evaluation-workflows/)
- [Release notes](https://github.com/IBM/ibm-watsonx-orchestrate-adk/releases)
- [Documentação geral](https://developer.watson-orchestrate.ibm.com/)
