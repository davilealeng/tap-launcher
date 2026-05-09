import sounddevice as sd
import numpy as np
import time
import subprocess
import webbrowser
import os



tapinhas = []

LIMITE_VOLUME = 0.6
JANELA_TEMPO = 1

ultimo_tapinha = 0
COOLDOWN_TAPINHA = 0.3


def abrir_programas():
    print("DOIS TAPINHAS DETECTADOS!")

    subprocess.Popen("wt")
    try:
        subprocess.Popen("github")
    except:
        print("GitHub Desktop não encontrado")

    webbrowser.open("https://open.spotify.com/playlist/25txN1LOtFMHXONRRgHpZ8")


def audio_callback(indata, frames, tempo, status):
    global tapinhas
    global ultimo_tapinha

    volume = np.linalg.norm(indata)

    agora = time.time()

    if volume > LIMITE_VOLUME:

        if agora - ultimo_tapinha > COOLDOWN_TAPINHA:

            print("TAPINHA")

            ultimo_tapinha = agora

            tapinhas.append(agora)

            tapinhas = [
                t for t in tapinhas
                if agora - t < JANELA_TEMPO
            ]

            if len(tapinhas) >= 2:

                abrir_programas()

                tapinhas = []


with sd.InputStream(callback=audio_callback):

    print("Ouvindo...")

    while True:
        pass