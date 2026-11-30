import unittest
from main import (
    EnvioEmail, EnvioSMS, EnvioPush, ServicoNotificacao,
    escolher_criador
)

class TestSistemaNotificacoes(unittest.TestCase):
    def test_factory_cria_email(self):
        self.assertIsInstance(escolher_criador("1").criar_estrategia(), EnvioEmail)

    def test_factory_cria_sms(self):
        self.assertIsInstance(escolher_criador("2").criar_estrategia(), EnvioSMS)

    def test_factory_cria_push(self):
        self.assertIsInstance(escolher_criador("3").criar_estrategia(), EnvioPush)

    def test_opcao_invalida(self):
        with self.assertRaises(ValueError):
            escolher_criador("9")

    def test_destinatario_vazio(self):
        servico = ServicoNotificacao(EnvioEmail())
        with self.assertRaises(ValueError):
            servico.notificar(" ", "Olá")

    def test_mensagem_vazia(self):
        servico = ServicoNotificacao(EnvioSMS())
        with self.assertRaises(ValueError):
            servico.notificar("11999999999", " ")

if __name__ == "__main__":
    unittest.main()
