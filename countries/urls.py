from django.urls import path
from countries.endpoints import CountriesAPI

urlpatterns = [
    path('countries', CountriesAPI.as_view(), name='countries'),

]