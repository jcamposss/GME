# GME: Gestão de Manutenção de Equipamentos

Aplicativo de desktop em Python (Tkinter + SQLite) para registrar ordens de serviço de manutenção de equipamentos.

> **Status:** protótipo. A tela de cadastro está pronta; salvar, excluir e somar o valor da OS ainda não estão ligados ao banco.

## O que a tela registra

Cliente, equipamento, marca, número de série, descrição, datas e horas de recebimento e de previsão, valor de serviços e de peças e técnico executante. Uma tabela abaixo lista as ordens de serviço.

## Como rodar

```bash
pip install pillow tkcalendar pytz
cd GME
python criarbd.py   # cria o banco dados.db
python main.py
```
