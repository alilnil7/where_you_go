from rest_framework import serializers
from .models import Place, Image


class ImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Image
        fields = ['image', 'position']


class PlaceSerializer(serializers.ModelSerializer):
    images = ImageSerializer(many=True, read_only=True)

    class Meta:
        model = Place
        fields = ['id', 'title', 'short_description', 'long_description', 'latitude', 'longitude', 'images']

