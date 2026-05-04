from rest_framework import serializers

from .models import News


class NewsSerializer(serializers.ModelSerializer):
    class Meta:
        model = News
        fields = [
            'id',
            'news_date',
            'title_ar',
            'title_en',
            'news_category',
            'body_ar',
            'body_en',
            'poster',
            'is_active',
            'created_at',
            'updated_at',
        ]
