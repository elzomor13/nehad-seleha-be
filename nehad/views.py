from rest_framework.generics import ListAPIView

from .models import News
from .serializers import NewsSerializer


class NewsListView(ListAPIView):
    serializer_class = NewsSerializer
    queryset = News.objects.filter(is_active=True).order_by('-news_date', '-created_at')
