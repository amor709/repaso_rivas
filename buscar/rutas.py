from flask import Blueprint, request, render_template, abort
from login.rutas import USUARIO_VALIDO
buscar_bp = Blueprint('buscar', __name__)

@buscar_bp.route('/buscar')
def buscar():
    error = None
    termino = request.args.get('q', '')
    if not termino:
        error = "Indica un término de búsqueda con ?q=algo"
        return error
    mensaje = f"Resultados de búsqueda para: {termino}"
    return render_template('confirmation.html',
                           mensaje=mensaje)

@buscar_bp.route('/buscar_user/<user>')
def buscar_user(user):
    if user != USUARIO_VALIDO:
        abort(404)
    return f"Usuario encontrado: {USUARIO_VALIDO}"