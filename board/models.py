from django.db import models

# Create your models here.
class Announcement(models.Model):
    title = models.CharField(max_length=80)
    content = models.TextField()
    author = models.CharField(max_length=40)
    is_important = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title}"