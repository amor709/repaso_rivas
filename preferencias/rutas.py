from flask import Blueprint, request, render_template, make_response, redirect, url_for
preferencias_bp = Blueprint('preferencias', __name__)

@preferencias_bp.route('/preferencias')
def preferencias():
    return render_template('preferencias.html')

@preferencias_bp.route('/guardar-preferencias', methods = ['POST'])
def guardar_preferencias():
    tema = request.form.get('tema', 'oscuro')
    fuente = request.form.get('fuente', 'mediano')
    idioma = request.form.get('idioma', 'es')

    resp = make_response("cookie establecida")
    resp.set_cookie('tema', tema)
    resp.set_cookie('fuente', fuente)
    resp.set_cookie('idioma', idioma)
    return resp

    # tema = request.form.get('tema', 'claro')
    # fuente = request.form.get('fuente', 'mediano')
    # idioma = request.form.get('idioma', 'es')


