from ApiEmail import Notificacao


if __name__ == "__main__":
    notificacao = Notificacao()

    resultado = notificacao.envia_notificacao(
        user="Joâo",
        titulo="teste de Api",
        descricao="Teste de envio de notificações via email para o aplicatico cheklist",
        area="TI",
        prioridade="Alta"
    )

    print(resultado)