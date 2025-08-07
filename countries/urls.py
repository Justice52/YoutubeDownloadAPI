from django.urls import path
from countries.endpoints import (
    CountriesAPI,
    YouTubeDownloadAPI,
    YouTubeInfoAPI,
                                 )


from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)
urlpatterns = [
    path('countries', CountriesAPI.as_view(), name='countries'),
    path('youtube', YouTubeDownloadAPI.as_view(), name='youtube'),
    path('youtubeinfo', YouTubeInfoAPI.as_view(), name='youtubeinfo'),
    path('schema', SpectacularAPIView.as_view(), name='schema'),
    path('docs/swagger', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('docs/redoc', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),

]