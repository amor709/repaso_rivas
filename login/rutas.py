from flask import Blueprint, request, render_template, redirect, url_for, abort

login_bp = Blueprint('login', __name__)

USUARIO_VALIDO = "alex"
PASSWORD_VALIDA = "1234"

@login_bp.route('/login', methods = ['GET', 'POST'])
def login():
    error = None
    user = None

    if request.method == 'POST':
        user = request.form.get("user")
        password = request.form.get("password")

        if not user or not password:
            error = "Debe introducir todos los datos"
        elif user == USUARIO_VALIDO and password == PASSWORD_VALIDA:
            mensaje = f"Bienvenido {user}. Ha iniciado sesión correctamente"
            # return render_template('confirmation.html', 
            #                mensaje=mensaje, 
            #                user=user)
            return redirect(url_for('confirmation.confirmation', user=user))

        else:
            error = "Usuario o contraseña inválidos."

    return render_template('login.html', 
                           error=error, 
                           user=user)



        
        


