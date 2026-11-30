# Sistema de Notificações

Projeto acadêmico demonstrativo em Python dos padrões:
- **Factory Method** (criacional): instancia a estratégia correspondente ao canal escolhido.
- **Strategy** (comportamental): permite trocar o algoritmo de envio sem alterar o serviço.

## Requisitos
Python 3.9 ou superior. Não utiliza bibliotecas externas.

## Executar
Abra o terminal na pasta `src` e execute:
```bash
python main.py
```

## Testes
Na pasta `src`, execute:
```bash
python -m unittest discover -s ../tests -v
```

## Limitação da prova de conceito
Os canais simulam o envio exibindo os dados no terminal. Não há integração real com provedores de e-mail, SMS ou serviços push, nem banco de dados.
