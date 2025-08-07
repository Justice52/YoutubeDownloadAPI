import os
import sys
import platform
from pathlib import Path

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from django_countries import countries

from countries.serializers import YouTube, MessageResponseSerializer

from drf_spectacular.utils import extend_schema, OpenApiResponse


class CountriesAPI(APIView):

    @extend_schema(
        summary='Get countries info',
        tags=['Countries'],

        responses={
            200:str
        }
    )
    def get(self, request):
        data = [
            {'code': code,
            'name': name,}

            for code, name in countries]

        countries_data = sorted(data, key=lambda c: c['code'])

        return Response(data=countries_data, status=status.HTTP_200_OK)


class YouTubeDownloadAPI(APIView):
    """API endpoint to download YouTube videos"""
    serializer_class = YouTube

    @extend_schema(
        summary='Download YouTube videos of the links',
        description='Uses the URL to download a YouTube video and returns a confirmation message.',
        tags=['YouTubeDownloadAPI'],
        responses={
            200: OpenApiResponse(
                response=str,
                description='✅ Video download was successful. Returns a success message.'
            ),
            400: OpenApiResponse(
                response=str,
                description='❌ Invalid URL or the video could not be downloaded.'
            )
        }
    )

    def get(self, request):
        """Download a YouTube video via POST request"""
        try:
            import yt_dlp
        except ImportError:
            return Response(
                {"error": "yt-dlp not installed. Install with: pip install yt-dlp"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        # Get URL from query parameters
        url = request.query_params.get('url')
        audio_only = request.query_params.get('audio_only', 'false').lower() == 'true'

        # Get URL from request body
        # url = request.data.get('url')
        # audio_only = request.data.get('audio_only', False)

        if not url:
            return Response(
                {"error": "URL is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            # Validate URL
            if 'youtube.com' not in url and 'youtu.be' not in url:
                return Response(
                    {"error": "Please provide a valid YouTube URL"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            result = self._download_video(url, audio_only)

            if result['success']:
                return Response({
                    "message": "Download completed successfully",
                    "filename": result['filename'],
                    "download_path": result['download_path'],
                    "url": url
                }, status=status.HTTP_200_OK)
            else:
                return Response({
                    "error": result['error']
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        except Exception as e:
            return Response(
                {"error": f"Unexpected error: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def _get_downloads_folder(self):
        """Get the system's Downloads folder path"""
        system = platform.system()

        if system == "Windows":
            # Windows Downloads folder
            downloads_path = Path.home() / "Downloads"
        elif system == "Darwin":  # macOS
            # macOS Downloads folder
            downloads_path = Path.home() / "Downloads"
        elif system == "Linux":
            # Linux Downloads folder
            downloads_path = Path.home() / "Downloads"
            # Alternative: check XDG_DOWNLOAD_DIR
            xdg_download = os.environ.get('XDG_DOWNLOAD_DIR')
            if xdg_download:
                downloads_path = Path(xdg_download)
        else:
            # Fallback to home directory
            downloads_path = Path.home() / "Downloads"

        # Create Downloads folder if it doesn't exist
        downloads_path.mkdir(exist_ok=True)

        return str(downloads_path)

    def _download_video(self, url, audio_only=False, output_path=None):
        """Internal method to handle video download"""

        # Create output directory if it doesn't exist
        os.makedirs(output_path, exist_ok=True)

        filename = None

        if audio_only:
            ydl_opts = {
                'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
            }
        else:
            ydl_opts = {
                'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
                'format': 'best',  # Download best quality available
            }

        try:
            import yt_dlp
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # Get video info first
                info = ydl.extract_info(url, download=False)
                title = info.get('title', 'Unknown')

                # Download the video
                ydl.download([url])

                # Determine filename
                if audio_only:
                    filename = f"{title}.mp3"
                else:
                    ext = info.get('ext', 'mp4')
                    filename = f"{title}.{ext}"

                return {
                    'success': True,
                    'filename': filename,
                    'title': title,
                    'download_path': output_path
                }

        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }


class YouTubeInfoAPI(APIView):
    """API endpoint to get YouTube video information without downloading"""

    @extend_schema(
        tags=['YouTubeInfoAPI'],
        responses={
            200: OpenApiResponse(response=MessageResponseSerializer, description="Success."),
            400: OpenApiResponse(response=MessageResponseSerializer, description="Bad request."),
        }
    )
    def post(self, request):
        """Get video info via POST request"""
        try:
            import yt_dlp
        except ImportError:
            return Response(
                {"error": "yt-dlp not installed"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        url = request.data.get('url')

        if not url:
            return Response(
                {"error": "URL is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
                info = ydl.extract_info(url, download=False)

                return Response({
                    "title": info.get('title'),
                    "duration": info.get('duration'),
                    "uploader": info.get('uploader'),
                    "view_count": info.get('view_count'),
                    "upload_date": info.get('upload_date'),
                    "description": info.get('description', '')[:500],  # First 500 chars
                }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response(
                {"error": f"Could not extract video info: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )