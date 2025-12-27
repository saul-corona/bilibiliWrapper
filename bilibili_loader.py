#!/usr/bin/env python3
"""
bilibili_loader.py

Specialized script for downloading Bilibili videos (and other complex sites).
Uses the yt-dlp engine to handle:
- DASH segregation (separate Audio/Video).
- HTTP Headers and anti-hotlink Referers.
- Automatic merging via FFmpeg.
- Browser cookie extraction for high quality (1080p+).
"""

import argparse
import sys
import os
from pathlib import Path
try:
    import yt_dlp
except ImportError:
    print("Error: The 'yt-dlp' library is not installed.")
    print("Install it by running: pip install yt-dlp")
    sys.exit(1)

def download_bilibili(url: str, output_dir: str, browser: str = None):
    """
    Downloads a Bilibili video using yt-dlp.
    Raises exceptions on error to allow handling at a higher level.
    """
    # Extractor configuration
    ydl_opts = {
        # Select the best video and best audio and merge them
        'format': 'bestvideo+bestaudio/best',
        
        # Final output format
        'merge_output_format': 'mp4',
        
        # File name template: /path/Title [ID].mp4
        'outtmpl': str(Path(output_dir) / '%(title)s [%(id)s].%(ext)s'),
        
        # Headers required to bypass Bilibili restrictions
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Referer': 'https://www.bilibili.com/',
        },
        
        # Verbosity options
        'quiet': False,
        'no_warnings': True,
        
        # If merge fails, don't delete original files
        'keepvideo': False, 
    }

    # If a browser was specified, use its cookies (Crucial for 1080p+) 
    if browser:
        print(f"[*] Extracting cookies from {browser} for authentication...")
        ydl_opts['cookiesfrombrowser'] = (browser, )

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print(f"[*] Processing: {url}")
        info = ydl.extract_info(url, download=True)
        print(f"\n[✔] Download completed: {info.get('title', 'Video')}")

def main():
    parser = argparse.ArgumentParser(
        description="Bilibili Downloader (yt-dlp Wrapper)",
        epilog="Examples:\n"
               "  %(prog)s 'https://www.bilibili.com/video/BV...'\n"
               "  %(prog)s 'URL1' 'URL2' 'URL3' --browser chrome\n"
               "  %(prog)s -f urls.txt\n"
               "  %(prog)s 'URL1' -f urls.txt --output ./downloads",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("urls", nargs="*", 
                        help="Bilibili video URL(s) (e.g. https://www.bilibili.com/video/BV...)")
    parser.add_argument("-f", "--file", 
                        help="Text file with URLs (one per line, lines starting with # are ignored)")
    parser.add_argument("-o", "--output", default=".", 
                        help="Output directory (default: current)")
    parser.add_argument("--browser", 
                        choices=["chrome", "firefox", "edge", "safari", "brave"],
                        help="Use browser cookies to access 1080p+ (requires being logged in the browser)")

    args = parser.parse_args()
    
    # Collect all URLs
    urls_to_download = []
    
    # URLs from command line arguments
    if args.urls:
        urls_to_download.extend(args.urls)
    
    # URLs from file
    if args.file:
        try:
            with open(args.file, 'r', encoding='utf-8') as f:
                # Read lines, strip whitespace and comments
                file_urls = [line.strip() for line in f 
                           if line.strip() and not line.strip().startswith('#')]
                urls_to_download.extend(file_urls)
                print(f"[*] Loaded {len(file_urls)} URL(s) from '{args.file}'")
        except FileNotFoundError:
            print(f"[✘] Error: File '{args.file}' not found")
            sys.exit(1)
        except Exception as e:
            print(f"[✘] Error reading file: {e}")
            sys.exit(1)
    
    # Validate that there is at least one URL
    if not urls_to_download:
        print("[✘] Error: You must provide at least one URL (directly or via file)")
        parser.print_help()
        sys.exit(1)
    
    # Create directory if it doesn't exist
    Path(args.output).mkdir(parents=True, exist_ok=True)
    
    # Process each URL
    total = len(urls_to_download)
    successful = 0
    failed = 0
    
    print(f"\n[*] Will process {total} video(s)\n")
    
    for i, url in enumerate(urls_to_download, 1):
        print(f"\n{'='*60}")
        print(f"[*] Downloading video {i}/{total}")
        print(f"{'='*60}")
        try:
            download_bilibili(url, args.output, args.browser)
            successful += 1
        except yt_dlp.utils.DownloadError as e:
            print(f"[✘] Download error for {url}: {e}")
            failed += 1
            if total > 1:
                print("[*] Continuing with next video...")
        except Exception as e:
            print(f"[✘] Unexpected error for {url}: {e}")
            failed += 1
            if total > 1:
                print("[*] Continuing with next video...")
    
    # Final summary
    print(f"\n{'='*60}")
    print(f"[✔] Process completed:")
    print(f"    - Total: {total} video(s)")
    print(f"    - Successful: {successful}")
    print(f"    - Failed: {failed}")
    print(f"{'='*60}")
    
    # Exit with error code if there were any failures
    if failed > 0:
        sys.exit(1)

if __name__ == "__main__":
    main()