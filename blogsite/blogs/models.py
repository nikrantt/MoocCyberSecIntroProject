import datetime

from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

class Blog(models.Model):
    title = models.CharField(max_length=200)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    notes = models.TextField()
    pub_date = models.DateTimeField('date published')
    is_private = models.BooleanField(default=False)

    def __str__(self):
        return self.title