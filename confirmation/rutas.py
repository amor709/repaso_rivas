from flask import Blueprint, request, render_template, redirect, url_for, abort

confirmation_bp = Blueprint('confirmation', __name__)

@confirmation_bp.route('/confirmation')
def confirmation():
        referer = request.headers.get('Referer')
        if referer and '/login' in referer:    
            user = request.args.get('user')
            mensaje = f"Bienvenido {user}. Ha iniciado sesión correctamente"
            return render_template('confirmation.html', 
                            mensaje=mensaje, 
                            user=user)
        else:
              abort(403)

        