#!/usr/bin/env python3
"""
bilibili_loader.py

Script especializado para descargar videos de Bilibili (y otros sitios complejos).
Utiliza el motor de yt-dlp para manejar:
- Segregación DASH (Audio/Video separado).
- Headers HTTP y Referers anti-hotlink.
- Fusión automática mediante FFmpeg.
- Extracción de cookies del navegador para alta calidad (1080p+).
"""

import argparse
import sys
import os
from pathlib import Path
try:
    import yt_dlp
except ImportError:
    print("Error: La librería 'yt-dlp' no está instalada.")
    print("Instálala ejecutando: pip install yt-dlp")
    sys.exit(1)

def download_bilibili(url: str, output_dir: str, browser: str = None):
    # Configuración del extractor
    ydl_opts = {
        # Selecciona el mejor video y el mejor audio y los fusiona
        'format': 'bestvideo+bestaudio/best',
        
        # Formato de salida final
        'merge_output_format': 'mp4',
        
        # Plantilla de nombre de archivo: /ruta/Titulo [ID].mp4
        'outtmpl': str(Path(output_dir) / '%(title)s [%(id)s].%(ext)s'),
        
        # Headers necesarios para engañar a Bilibili
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Referer': 'https://www.bilibili.com/',
        },
        
        # Opciones de verbosidad
        'quiet': False,
        'no_warnings': True,
        
        # Si falla el merge, no borrar los archivos originales
        'keepvideo': False, 
    }

    # Si se especificó un navegador, usar sus cookies (Crucial para 1080p+) 
    if browser:
        print(f"[*] Extrayendo cookies de {browser} para autenticación...")
        ydl_opts['cookiesfrombrowser'] = (browser, )

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"[*] Procesando: {url}")
            info = ydl.extract_info(url, download=True)
            print(f"\n[✔] Descarga completada: {info.get('title', 'Video')}")
            
    except yt_dlp.utils.DownloadError as e:
        print(f"\n[✘] Error de descarga: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n[✘] Error inesperado: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Descargador de Bilibili (Wrapper de yt-dlp)")
    parser.add_argument("url", help="URL del video de Bilibili (ej. https://www.bilibili.com/video/BV...)")
    parser.add_argument("-o", "--output", default=".", help="Directorio de salida (default: actual)")
    parser.add_argument("--browser", 
                        choices=["chrome", "firefox", "edge", "safari", "brave"],
                        help="Usar cookies del navegador para acceder a 1080p+ (requiere estar logueado en el navegador)")

    args = parser.parse_args()
    
    # Crear directorio si no existe
    Path(args.output).mkdir(parents=True, exist_ok=True)
    
    download_bilibili(args.url, args.output, args.browser)

if __name__ == "__main__":
    main()