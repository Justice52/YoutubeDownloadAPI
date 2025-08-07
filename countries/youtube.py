#!/usr/bin/env python3
"""
Simple YouTube Video Downloader using yt-dlp
Usage: python download_youtube.py <video_url>
"""
"""
import sys
import os

try:
    import yt_dlp
except ImportError:
    print("yt-dlp not installed. Install with: pip install yt-dlp")
    sys.exit(1)


def download_video(url, output_path="./downloads"):
    # Download YouTube video

    # Create output directory if it doesn't exist
    os.makedirs(output_path, exist_ok=True)

    # Configure yt-dlp options
    ydl_opts = {
        'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
        'format': 'best[height<=720]',  # Download best quality up to 720p
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading: {url}")
            ydl.download([url])
            print("Download completed!")

    except Exception as e:
        print(f"Error downloading video: {str(e)}")


def download_audio_only(url, output_path="./downloads"):
    # Download only audio from YouTube video

    os.makedirs(output_path, exist_ok=True)

    ydl_opts = {
        'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading audio: {url}")
            ydl.download([url])
            print("Audio download completed!")

    except Exception as e:
        print(f"Error downloading audio: {str(e)}")


def main():
    # PASTE YOUR YOUTUBE URL HERE:
    url = "https://www.youtube.com/watch?v=dCLhUialKPQ"  # <- Change this URL!

    # Set to True if you want audio only
    audio_only = False

    if not url or url == "https://www.youtube.com/watch?v=dQw4w9WgXcQ":
        print("⚠️  Please edit the script and paste your YouTube URL where it says 'Change this URL!'")
        return

    if audio_only:
        download_audio_only(url)
    else:
        download_video(url)


if __name__ == "__main__":
    main()

"""

# !/usr/bin/env python3
"""
Simple YouTube Video Downloader using yt-dlp
Usage: python download_youtube.py <video_url>
"""
"""
import sys
import os

try:
    import yt_dlp
except ImportError:
    print("yt-dlp not installed. Install with: pip install yt-dlp")
    sys.exit(1)


def download_video(url, output_path="./downloads"):
    # Download YouTube video

    # Create output directory if it doesn't exist
    os.makedirs(output_path, exist_ok=True)

    # Configure yt-dlp options for HD quality
    ydl_opts = {
        'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
        # 'format': 'best[height<=1080]',  # Download best quality up to 1080p
        # Alternative formats (uncomment the one you prefer):
        # 'format': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',  # Ensures best video+audio combo
         'format': 'best',  # Download absolute best quality available
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading in HD: {url}")
            ydl.download([url])
            print("HD Download completed!")

    except Exception as e:
        print(f"Error downloading video: {str(e)}")


def download_audio_only(url, output_path="./downloads"):
    # Download only audio from YouTube video

    os.makedirs(output_path, exist_ok=True)

    ydl_opts = {
        'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading audio: {url}")
            ydl.download([url])
            print("Audio download completed!")

    except Exception as e:
        print(f"Error downloading audio: {str(e)}")


def main():
    # PASTE YOUR YOUTUBE URL HERE:
    url = "http://www.youtube.com"  # <- Change this URL!

    # Set to True if you want audio only
    audio_only = False

    if not url or url == "https://www.youtube.com/watch?v=dQw4wcQ":
        print("⚠️  Please edit the script and paste your YouTube URL where it says 'Change this URL!'")
        return

    if audio_only:
        download_audio_only(url)
    else:
        download_video(url)


if __name__ == "__main__":
    main()
"""



my_list = ['apple','mango','orange']
print(f'The popped items are:{my_list.pop(2)}')
print(f'The updated items are:{my_list}')