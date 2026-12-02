from django.db import models
from datetime import datetime

# Phigros Fanmade Charts
class PhigrosFanmadeChart(models.Model):
    title = models.CharField(max_length=80)
    difficulty = models.CharField(max_length=10)
    date = models.DateField()
    composer = models.CharField(max_length=80)
    illustrator = models.CharField(max_length=80)
    charter = models.CharField(max_length=80)
    bpm = models.FloatField()
    offset = models.FloatField()
    notenum = models.IntegerField()
    bilibili_bv = models.CharField(max_length=10, blank=True)
    phira_id = models.IntegerField(blank=True, null=True)
    phizone_id = models.CharField(max_length=36, blank=True)

    def __str__(self):
        return f'{self.title} [{self.difficulty}]'

# Notanote Analyser User Data
class NotanoteUserData(models.Model):
    username = models.CharField(max_length=30, primary_key=True)
    nickname = models.CharField(max_length=30)
    anonymous = models.BooleanField(default=False)
    nrk = models.FloatField()
    save_data = models.JSONField(blank=True)
    time = models.DateTimeField(default=datetime.now)

    class Meta:
        verbose_name_plural = 'Notanote user data'

    def __str__(self):
        return self.username

# Posts
class Post(models.Model):
    title = models.CharField(max_length=80)
    date = models.DateField()
    tags = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.title
    
# Books
class Book(models.Model):
    title = models.CharField(max_length=80)
    author = models.CharField(max_length=80)
    publisher = models.CharField(max_length=80)
    edition = models.CharField(max_length=80)

    def __str__(self):
        return f'《{self.title}》{self.author}'
