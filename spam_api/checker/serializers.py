from rest_framework import serializers

class EmailInputSerializer(serializers.Serializer):
    subject = serializers.CharField()
    body = serializers.CharField()
