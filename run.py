from app import create_app, db
from app.models.user import User

app = create_app()


def criar_admin_inicial():
    """Cria um administrador de desenvolvimento, caso ainda não exista."""
    email = "admin@local.test"
    if not User.query.filter_by(email=email).first():
        admin = User(nome="Administrador", email=email, tipo_usuario="admin")
        admin.definir_senha("admin123")
        db.session.add(admin)
        db.session.commit()


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        criar_admin_inicial()
    app.run(debug=True)
