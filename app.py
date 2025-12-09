from flask import Flask, render_template, request
from config import Config


from login.rutas import login_bp
from buscar.rutas import buscar_bp
from confirmation.rutas import confirmation_bp
from preferencias.rutas import preferencias_bp

app = Flask(__name__)
app.register_blueprint(login_bp)
app.register_blueprint(buscar_bp)
app.register_blueprint(confirmation_bp)
app.register_blueprint(preferencias_bp)
app.config.from_object(Config)

@app.errorhandler(403)
def error_403(e):
    return render_template('403.html')

# @app.route('/')
# def leer_cookies():
#     tema = request.form.get('tema', 'oscuro')
#     fuente = request.form.get('fuente', 'mediano')
#     idioma = request.form.get('idioma', 'es')
#     return f"Tema actual: {tema}"


 
if __name__ == '__main__':
    app.run()

