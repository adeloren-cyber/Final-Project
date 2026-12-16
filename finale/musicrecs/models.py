from django.db import models

# Create your models here.

class song_input(models.Model):
   dateAdded = models.DateField(auto_now_add=True)
   songAdded = models.TextField(blank=True)
   moodCategory = models.TextField(blank=True)

   def __str__(self):
       return f"{self.dateAdded}: {self.songAdded[:40]}..."

class mood(models.Model):
    songSelected = models.TextField(blank=True)

    def __str__(self):
        return f"{self.moodCategory}: {self.songSelected[:40]}..."