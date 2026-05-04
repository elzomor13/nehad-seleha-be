from django.contrib.auth.models import User
from django.db import models


class NewsCategory(models.TextChoices):
    SHOW_NEWS = 'SHOW_NEWS', 'Show news'
    THEATER_NEWS = 'THEATER_NEWS', 'Theater news'


class News(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, related_name='news_created_by', on_delete=models.DO_NOTHING)
    updated_by = models.ForeignKey(User, related_name='news_updated_by', on_delete=models.DO_NOTHING)
    news_date = models.DateField()
    title_ar = models.TextField()
    title_en = models.TextField(null=True, blank=True)
    news_category = models.CharField(max_length=20, choices=NewsCategory.choices, default=NewsCategory.SHOW_NEWS.value)
    body_ar = models.TextField()
    body_en = models.TextField(null=True, blank=True)
    poster = models.ImageField(upload_to='news_posters', null=True, blank=True)
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return self.title_ar
