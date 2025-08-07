from django.conf import settings
from rest_framework import serializers



class YouTube(serializers.Serializer):
    "Serializer for YouTube"
    def get_url(self):
        pass


class MessageResponseSerializer(serializers.Serializer):
    message = serializers.CharField()

