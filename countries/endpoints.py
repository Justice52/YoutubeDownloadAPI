from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from django_countries import countries


class CountriesAPI(APIView):
    def get(self, request):
        data = [
            {'code': code,
            'name': name,}

            for code, name in countries]

        countries_data = sorted(data, key=lambda c: c['code'])

        return Response(data=countries_data, status=status.HTTP_200_OK)
