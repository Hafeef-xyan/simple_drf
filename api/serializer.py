from rest_framework import serializers
from . models import Item

class IteamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = '__all__'