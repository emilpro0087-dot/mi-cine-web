import re
from flask import Blueprint, Response

subtitulos_bp = Blueprint('subtitulos', __name__)

SUBTITULOS_VTT_BASE = """WEBVTT

1
00:00:08.000 --> 00:00:13.000
[Musica drammatica] Ciao a tutti, bentornati. (applausi)

2
00:00:19.000 --> 00:00:23.000
♪ Suono di chitarra ♪ Credevate davvero che sarei rimasto tranquillo a casa?

3
00:00:24.000 --> 00:00:28.000
[RUMORE DI TUONO] Non finché il multiverso è in pericolo.
"""

def limpiar_solo_voz(vtt_text):
    lineas_limpias = []
    for linea in vtt_text.splitlines():
        if "-->" in linea or linea.strip().isdigit() or linea.strip() == "WEBVTT" or linea.strip() == "":
            lineas_limpias.append(linea)
        else:
            txt = re.sub(r'[♪♫#♬♩]', '', linea)
            txt = re.sub(r'\[.*?\]', '', txt)
            txt = re.sub(r'\(.*?\)', '', txt)
            txt = re.sub(r'^[A-ZÀ-Ú0-9_\s]+:\s*', '', txt).strip()
            if txt:
                lineas_limpias.append(txt)
    return "\n".join(lineas_limpias)

@subtitulos_bp.route('/subtitulos.vtt')
def obtener_subtitulos():
    contenido = limpiar_solo_voz(SUBTITULOS_VTT_BASE)
    return Response(contenido, mimetype='text/vtt')
