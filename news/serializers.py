from rest_framework import serializers
from .models import News24


class News24Serializers(serializers.ModelSerializer):
    class Meta:
        model = News24
        fields = ['id', 'title', 'description', 'image']