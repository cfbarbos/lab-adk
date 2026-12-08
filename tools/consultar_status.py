from ibm_watsonx_orchestrate.agent_builder.tools import tool


@tool()
def consultar_status_solicitacao(protocolo: str) -> dict:
    """Consulta o status de uma solicitacao ficticia usando seu protocolo NUC-XXXX.

    Args:
        protocolo: Numero do protocolo, por exemplo NUC-1001.

    Returns:
        Dicionario com protocolo, status, descricao e previsao ou mensagem de erro.
    """
    solicitacoes = {
        "NUC-1001": {
            "status": "Em analise",
            "descricao": "Validacao de documentos recebidos",
            "previsao": "12/12/2026",
        },
        "NUC-1002": {
            "status": "Concluida",
            "descricao": "Solicitacao processada com sucesso",
            "previsao": "Finalizada em 07/12/2026",
        },
        "NUC-1003": {
            "status": "Pendente de informacoes",
            "descricao": "Aguardando complemento de dados do solicitante",
            "previsao": "Nao definida",
        },
    }
    chave = protocolo.strip().upper()
    dados = solicitacoes.get(chave)
    if dados is None:
        return {
            "protocolo": chave,
            "encontrado": False,
            "mensagem": "Protocolo nao encontrado na base demonstrativa",
        }
    return {"protocolo": chave, "encontrado": True, **dados}
