# DoaAê

Aplicação Django para aproximar pessoas doadoras de instituições que recebem doações.

## Executar localmente

Com Python compatível com Django 6.1 instalado:

```powershell
cd DoaAe
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Acesse `http://127.0.0.1:8000/`. O painel administrativo fica em `/admin/`.
O primeiro acesso cria o banco SQLite em `db.sqlite3`; fotos de doações ficam em `media/` durante o desenvolvimento.

## Funcionalidades

- Cadastro e login de doadores e instituições.
- Publicação e busca de ofertas por texto, categoria e cidade, com foto opcional.
- Publicação de necessidades por instituições.
- Aceite de ofertas e acompanhamento dos estados disponível, aceita, entregue e cancelada.
- Agendamento de data, horário e local de entrega entre as partes.
- Administração de perfis, ofertas, necessidades e agendamentos pelo Django Admin.
- Layout responsivo, navegação por teclado, rótulos de formulário e respeito à preferência por movimento reduzido.

O envio de e-mails está configurado para o console de desenvolvimento. Não há integração de pagamentos, chat interno nem configuração de hospedagem neste projeto; o agendamento e a atualização de status são feitos pelos participantes no painel.
