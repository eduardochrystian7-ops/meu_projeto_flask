from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "output" / "pdf" / "guia_estudo_apresentacao_flask_mvc.pdf"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleCustom", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=24, leading=29, alignment=TA_CENTER, textColor=colors.HexColor("#0F172A"), spaceAfter=12))
styles.add(ParagraphStyle(name="Subtitle", parent=styles["BodyText"], alignment=TA_CENTER, fontSize=11, leading=15, textColor=colors.HexColor("#475569"), spaceAfter=22))
styles.add(ParagraphStyle(name="H1", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=colors.HexColor("#0369A1"), spaceBefore=10, spaceAfter=8))
styles.add(ParagraphStyle(name="H2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=12, leading=15, textColor=colors.HexColor("#0F172A"), spaceBefore=8, spaceAfter=5))
styles.add(ParagraphStyle(name="BodyCustom", parent=styles["BodyText"], fontName="Helvetica", fontSize=10.2, leading=14, textColor=colors.HexColor("#1E293B"), spaceAfter=7))
styles.add(ParagraphStyle(name="BulletCustom", parent=styles["BodyText"], fontSize=10, leading=13, leftIndent=14, firstLineIndent=-9, bulletIndent=2, spaceAfter=4))
styles.add(ParagraphStyle(name="Callout", parent=styles["BodyText"], fontSize=10.2, leading=14, textColor=colors.HexColor("#0C4A6E"), backColor=colors.HexColor("#E0F2FE"), borderColor=colors.HexColor("#7DD3FC"), borderWidth=0.5, borderPadding=9, borderRadius=4, spaceBefore=5, spaceAfter=11))
styles.add(ParagraphStyle(name="Small", parent=styles["BodyText"], fontSize=8.5, leading=11, textColor=colors.HexColor("#64748B")))


def p(text, style="BodyCustom"):
    return Paragraph(text, styles[style])


def bullet(text):
    return Paragraph(text, styles["BulletCustom"], bulletText="•")


def section(title, body, bullets=None, callout=None):
    items = [p(title, "H1"), p(body)]
    if bullets:
        items.extend(bullet(item) for item in bullets)
    if callout:
        items.append(p(callout, "Callout"))
    return items


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#CBD5E1"))
    canvas.line(1.7 * cm, 1.35 * cm, A4[0] - 1.7 * cm, 1.35 * cm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#64748B"))
    canvas.drawString(1.7 * cm, 0.85 * cm, "Guia de estudo - Projeto Flask MVC")
    canvas.drawRightString(A4[0] - 1.7 * cm, 0.85 * cm, f"Pagina {doc.page}")
    canvas.restoreState()


story = []
story += [Spacer(1, 2.1 * cm), p("Guia de Estudo", "TitleCustom"), p("Apresentacao do Projeto de Backend com Flask e Arquitetura MVC", "Subtitle")]
cover = Table([[p("<b>Objetivo do projeto</b><br/>Criar uma plataforma de usuarios em Flask, com cadastro, login, persistencia SQL e controle administrativo.", "BodyCustom")]], colWidths=[15.5 * cm])
cover.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F0F9FF")), ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#7DD3FC")), ("LEFTPADDING", (0, 0), (-1, -1), 14), ("RIGHTPADDING", (0, 0), (-1, -1), 14), ("TOPPADDING", (0, 0), (-1, -1), 14), ("BOTTOMPADDING", (0, 0), (-1, -1), 14)]))
story += [cover, Spacer(1, 1.1 * cm), p("Como usar este material", "H2"), p("Leia cada secao como uma fala curta para o professor. O foco e explicar o que cada parte faz e como todas trabalham juntas."), p("Dica: na demonstracao, abra o sistema, cadastre um usuario, faca login, mostre o perfil e depois entre como administrador para abrir a lista de usuarios.", "Callout"), PageBreak()]

story += section("1. Visao geral do sistema", "O sistema e uma aplicacao web de backend feita em Flask. Ele permite que pessoas criem uma conta, entrem no sistema e consultem seu perfil. Os dados sao persistidos em um banco SQL e um usuario administrador pode consultar todos os cadastros.", ["Flask e o framework web responsavel por receber requisicoes e devolver paginas.", "MVC organiza o codigo em Model, View e Controller, reduzindo mistura de responsabilidades.", "SQLAlchemy faz a comunicacao entre as classes Python e as tabelas do banco de dados."], "Frase para apresentar: 'Nosso sistema organiza usuarios e permissoes em uma aplicacao Flask, usando MVC e persistencia em banco de dados.'")
story += section("2. Estrutura de pastas", "A separacao por diretorios mostra onde cada responsabilidade fica no projeto.", ["<b>app/__init__.py:</b> cria a aplicacao, inicia o SQLAlchemy e registra as rotas.", "<b>app/config.py:</b> concentra chave secreta e URL do banco.", "<b>app/models/:</b> contem as classes que representam as tabelas.", "<b>app/controllers/:</b> contem as rotas, validacoes e regras de negocio.", "<b>app/templates/:</b> contem as paginas HTML renderizadas pelo Flask/Jinja2.", "<b>app/static/:</b> contem o CSS da interface.", "<b>run.py:</b> e o ponto de entrada que cria tabelas e inicia o servidor."])
story += [PageBreak()]

story += section("3. MVC na pratica", "MVC significa Model-View-Controller. No projeto, cada camada tem uma funcao clara.")
table_data = [[p("<b>Camada</b>", "Small"), p("<b>Responsabilidade</b>", "Small"), p("<b>Exemplo no projeto</b>", "Small")], [p("Model", "Small"), p("Representa e acessa os dados", "Small"), p("User e a tabela usuarios", "Small")], [p("View", "Small"), p("Mostra a interface para o usuario", "Small"), p("login.html, perfil.html", "Small")], [p("Controller", "Small"), p("Recebe a requisicao e decide o fluxo", "Small"), p("auth_controller.py", "Small")]]
table = Table(table_data, colWidths=[3 * cm, 6 * cm, 6.5 * cm])
table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E0F2FE")), ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7), ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
story += [table, Spacer(1, 12), p("Fluxo MVC", "H2"), p("Usuario envia uma requisicao -> Controller recebe -> Model consulta ou grava no banco -> Controller escolhe a View -> Flask devolve o HTML ao navegador."), p("Isso facilita manutencao: se a tela mudar, normalmente alteramos o template; se a regra de login mudar, alteramos o controller; se a tabela mudar, alteramos o model.", "Callout")]
story += section("4. Banco de dados e persistencia", "O projeto usa SQLAlchemy, um ORM. ORM permite trabalhar com tabelas usando objetos Python, sem escrever SQL manual em cada operacao.", ["A classe <b>User</b> mapeia a tabela <b>usuarios</b>.", "Campos principais: id, nome, email, senha e tipo_usuario.", "O e-mail e unico, evitando duas contas com o mesmo endereço.", "SQLite e o banco padrao: o arquivo app.db e criado localmente. O projeto tambem aceita MySQL ao configurar DATABASE_URL no arquivo .env.", "db.create_all() cria as tabelas que ainda nao existirem."])
story += [PageBreak()]
story += section("5. Cadastro, login e seguranca", "O auth_controller concentra o ciclo de autenticacao. Ele recebe formularios, valida dados e controla a sessao do usuario.", ["<b>Cadastro:</b> verifica se os campos foram preenchidos e se o e-mail ainda nao existe; depois grava o novo usuario.", "<b>Senha:</b> nao e salva em texto puro. O sistema gera um hash com Werkzeug e compara o hash no login.", "<b>Login:</b> valida e-mail e senha e salva user_id, user_nome e user_tipo na sessao.", "<b>Logout:</b> limpa a sessao e encerra o acesso autenticado.", "<b>Perfil:</b> exige user_id na sessao; sem login, redireciona para a pagina de entrada."])
story += section("6. Administrador e permissoes", "Existem dois tipos de usuario: comum e admin. O tipo e salvo no campo tipo_usuario e define quais recursos a pessoa pode usar.", ["A rota /admin/usuarios primeiro verifica se existe um usuario logado.", "Depois confirma se user_tipo e igual a admin.", "Somente entao consulta todos os usuarios no banco e renderiza a lista administrativa.", "No inicio do projeto, run.py cria um administrador de desenvolvimento: admin@local.test / admin123. Essa credencial deve ser alterada antes de uso real."])
story += section("7. Interface e rotas", "As Views sao templates Jinja2. Elas reaproveitam o layout base.html e exibem links conforme a sessao do usuario.", ["/: pagina inicial.", "/cadastro: cria uma conta (GET mostra formulario; POST grava dados).", "/login: autentica o usuario.", "/perfil: mostra os dados do usuario logado.", "/logout: encerra a sessao.", "/admin/usuarios: lista todos os usuarios para administradores."])
story += [PageBreak()]

story += section("8. Como executar", "Para apresentar, execute estes passos no terminal do projeto:")
commands = Table([[p("1. Ative o ambiente", "Small"), p(".\\.venv\\Scripts\\Activate.ps1", "Small")], [p("2. Inicie o sistema", "Small"), p("python run.py", "Small")], [p("3. Abra no navegador", "Small"), p("http://127.0.0.1:5000", "Small")]], colWidths=[5 * cm, 10.5 * cm])
commands.setStyle(TableStyle([("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#F1F5F9")), ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")), ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
story += [commands, Spacer(1, 12)]
story += section("9. Roteiro sugerido para demonstracao", "Use este roteiro em aproximadamente 5 minutos de demonstracao tecnica.", ["1. Apresente o objetivo: usuarios, login, banco e admin.", "2. Mostre a estrutura de pastas e explique MVC rapidamente.", "3. Abra a pagina inicial e cadastre um usuario novo.", "4. Faca login com esse usuario e abra o perfil.", "5. Saia, entre como administrador e abra o painel de usuarios.", "6. Mostre que o novo usuario aparece na lista, provando a persistencia no banco.", "7. Finalize explicando que SQLite e o banco atual e que MySQL pode ser configurado via .env."])
story += section("10. Perguntas que o professor pode fazer", "Respostas curtas para revisar antes da apresentacao.", ["<b>Por que MVC?</b> Para separar dados, interface e regras de negocio, deixando o projeto mais organizado e facil de manter.", "<b>Onde fica o banco?</b> Por padrao, no arquivo app.db do SQLite. A configuracao permite trocar para MySQL.", "<b>Como a senha e protegida?</b> Com hash gerado pelo Werkzeug; a senha original nao e salva no banco.", "<b>Como o sistema sabe quem e admin?</b> Pelo campo tipo_usuario e pela validacao feita na rota administrativa.", "<b>Existe uma API REST?</b> Nao, porque este projeto usa paginas Jinja renderizadas pelo servidor. Uma API seria necessaria somente para um front-end separado ou aplicativo mobile."])
story += [Spacer(1, 10), p("Checklist final", "H2"), p("Antes da entrega: teste cadastro, login, perfil, logout e painel admin; confirme que o app.db foi criado; nao envie .env; e distribua as partes da apresentacao entre o grupo.", "Callout")]

doc = SimpleDocTemplate(str(OUTPUT), pagesize=A4, rightMargin=1.7 * cm, leftMargin=1.7 * cm, topMargin=1.55 * cm, bottomMargin=1.75 * cm, title="Guia de Estudo - Projeto Flask MVC", author="Projeto Flask MVC")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUTPUT)
