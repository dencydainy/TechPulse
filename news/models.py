from django.db import models
from tools.models import Tool

class News(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    source = models.CharField(max_length=200)
    published_at = models.DateTimeField()
    related_tool = models.ForeignKey(
        Tool,
        on_delete=models.CASCADE,
        related_name='news_articles'
    )

    def __str__(self):
        return self.title