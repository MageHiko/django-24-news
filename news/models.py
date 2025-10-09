from django.db import models


class News24(models.Model):
    title = models.CharField(max_length = 100)
    description = models.TextField()
    image = models.URLField()

    class Meta:
        db_table = 'news24'

    def __str__(self):
        return self.title
