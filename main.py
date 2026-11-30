"""
Sistema de Notificações
Demonstra os padrões Factory Method (criacional) e Strategy (comportamental).

Execução:
    python main.py
"""

from abc import ABC, abstractmethod


# ============================================================
# PADRÃO STRATEGY (COMPORTAMENTAL)
# Define uma família de algoritmos de envio intercambiáveis.
# ============================================================

class EstrategiaEnvio(ABC):
    """Contrato comum para todas as estratégias de envio."""

    @abstractmethod
    def enviar(self, destinatario: str, mensagem: str) -> bool:
        pass


class EnvioEmail(EstrategiaEnvio):
    def enviar(self, destinatario: str, mensagem: str) -> bool:
        print(f"[E-MAIL] Para: {destinatario} | Mensagem: {mensagem}")
        return True


class EnvioSMS(EstrategiaEnvio):
    def enviar(self, destinatario: str, mensagem: str) -> bool:
        print(f"[SMS] Para: {destinatario} | Mensagem: {mensagem}")
        return True


class EnvioPush(EstrategiaEnvio):
    def enviar(self, destinatario: str, mensagem: str) -> bool:
        print(f"[PUSH] Para: {destinatario} | Mensagem: {mensagem}")
        return True


# ============================================================
# CONTEXTO: utiliza uma estratégia sem conhecer seus detalhes.
# ============================================================

class ServicoNotificacao:
    def __init__(self, estrategia: EstrategiaEnvio):
        self._estrategia = estrategia

    def definir_estrategia(self, estrategia: EstrategiaEnvio) -> None:
        self._estrategia = estrategia

    def notificar(self, destinatario: str, mensagem: str) -> bool:
        if not destinatario.strip():
            raise ValueError("O destinatário não pode estar vazio.")
        if not mensagem.strip():
            raise ValueError("A mensagem não pode estar vazia.")

        resultado = self._estrategia.enviar(destinatario, mensagem)
        print("Status:", "Enviada com sucesso" if resultado else "Falha no envio")
        return resultado


# ============================================================
# PADRÃO FACTORY METHOD (CRIACIONAL)
# Cada criador concreto decide qual estratégia de envio criar.
# ============================================================

class CriadorNotificacao(ABC):
    @abstractmethod
    def criar_estrategia(self) -> EstrategiaEnvio:
        pass

    def obter_servico(self) -> ServicoNotificacao:
        return ServicoNotificacao(self.criar_estrategia())


class CriadorEmail(CriadorNotificacao):
    def criar_estrategia(self) -> EstrategiaEnvio:
        return EnvioEmail()


class CriadorSMS(CriadorNotificacao):
    def criar_estrategia(self) -> EstrategiaEnvio:
        return EnvioSMS()


class CriadorPush(CriadorNotificacao):
    def criar_estrategia(self) -> EstrategiaEnvio:
        return EnvioPush()


def escolher_criador(opcao: str) -> CriadorNotificacao:
    """Seleciona o criador correspondente à opção informada."""
    criadores = {
        "1": CriadorEmail,
        "2": CriadorSMS,
        "3": CriadorPush,
    }
    classe_criadora = criadores.get(opcao)
    if classe_criadora is None:
        raise ValueError("Opção inválida. Escolha 1, 2 ou 3.")
    return classe_criadora()


def executar():
    print("=" * 42)
    print("       SISTEMA DE NOTIFICAÇÕES")
    print("=" * 42)
    print("1 - E-mail")
    print("2 - SMS")
    print("3 - Push")

    opcao = input("Escolha o canal: ").strip()
    destinatario = input("Destinatário (e-mail, telefone ou ID): ").strip()
    mensagem = input("Mensagem: ").strip()

    try:
        criador = escolher_criador(opcao)
        servico = criador.obter_servico()
        servico.notificar(destinatario, mensagem)
    except ValueError as erro:
        print("Erro:", erro)


if __name__ == "__main__":
    executar()
