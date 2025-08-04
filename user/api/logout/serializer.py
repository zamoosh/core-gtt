from rest_framework import serializers

class ReadLogoutSerializer(serializers.Serializer):
    msg = serializers.CharField()
