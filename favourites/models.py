from django.db import models

class Favourite(models.Model):
    user_email = models.EmailField()
    movie_id = models.IntegerField()
    movie_title = models.CharField(max_length=200)
    movie_poster = models.URLField(blank=True)
    added_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user_email} - {self.movie_title}"