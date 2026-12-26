import shutil
import sys
import time
from pathlib import Path

import yt_dlp


def descargar_contenido(
    url: str,
    carpeta_salida: str | Path = Path.home() / "Downloads",
    solo_audio: bool = False,
) -> None:
    destino = Path(carpeta_salida)
    destino.mkdir(parents=True, exist_ok=True)

    tiene_ffmpeg = shutil.which("ffmpeg") is not None

    if solo_audio:
        formato = "bestaudio/best"
    elif tiene_ffmpeg:
        formato = "bestvideo[ext=mp4]+bestaudio[ext=m4a]/bestvideo+bestaudio/best"
    else:
        formato = "best[ext=mp4]/best"

    opciones = {
        "format": formato,
        "outtmpl": str(destino / "%(title)s.%(ext)s"),
        "merge_output_format": "mp4",
        "noplaylist": True,
        "quiet": False,
        "ignoreerrors": False,
        "retries": 5,  # reintenta si falla la red
        "socket_timeout": 20,
        "restrictfilenames": False,  # permite títulos con acentos
        "user_agent": (  # algunas webs bloquean bots por defecto
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        ),
    }

    if solo_audio and tiene_ffmpeg:
        opciones["postprocessors"] = [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ]

    # Si el sitio pide login, descomenta esto y usa tu navegador ya autenticado:
    # opciones["cookiesfrombrowser"] = ("chrome",)  # o ("firefox",), ("edge",)...

    if not tiene_ffmpeg:
        print(
            "Aviso: FFmpeg no está instalado. Se descargará el mejor formato único "
            "(normalmente hasta 720p). Instala FFmpeg para 1080p/4K."
        )

    intentos = 3
    for i in range(1, intentos + 1):
        try:
            with yt_dlp.YoutubeDL(opciones) as ydl:
                info = ydl.extract_info(url, download=True)

                if info is None:
                    raise yt_dlp.utils.DownloadError("El sitio no devolvió contenido.")

                if "entries" in info:  # playlists / galerías
                    print(f"\nSe descargaron {len(info['entries'])} elementos.")
                else:
                    print(f"\nDescarga completada: {info.get('title')}")
                print(f"Guardado en: {destino}")
                return
        except yt_dlp.utils.DownloadError as e:
            print(f"\nError al descargar ({i}/{intentos}): {e}")
            if i < intentos:
                time.sleep(3)
    print("No se pudo descargar después de varios intentos.")


if __name__ == "__main__":
    url_video = input("Pega la URL del contenido (video, audio, imagen o playlist): ").strip()
    if not url_video:
        print("No ingresaste ninguna URL.")
        sys.exit(0)

    tipo = input("¿Qué deseas descargar? (v)ideo / (a)udio / (i)mágenes [v]: ").strip().lower()
    if tipo == "a":
        descargar_contenido(url_video, solo_audio=True)
    elif tipo == "i":
        # Para imágenes/galerías (Instagram, páginas web con fotos)
        descargar_contenido(url_video)
    else:
        descargar_contenido(url_video)
