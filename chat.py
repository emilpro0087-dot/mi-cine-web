from flask_socketio import SocketIO, emit

socketio = SocketIO(cors_allowed_origins="*")
usuarios_conectados = 0

@socketio.on('connect')
def manejar_conexion():
    global usuarios_conectados
    usuarios_conectados += 1
    emit('actualizar_contador', {'total': usuarios_conectados}, broadcast=True)

@socketio.on('disconnect')
def manejar_desconexion():
    global usuarios_conectados
    usuarios_conectados = max(0, usuarios_conectados - 1)
    emit('actualizar_contador', {'total': usuarios_conectados}, broadcast=True)

@socketio.on('nuevo_mensaje')
def manejar_mensaje(data):
    usuario = str(data.get('usuario', 'Invitado'))[:20]
    texto = str(data.get('texto', ''))[:200]
    if texto.strip():
        emit('recibir_mensaje', {
            'usuario': usuario,
            'texto': texto
        }, broadcast=True)
