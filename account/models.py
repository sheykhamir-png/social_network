from django.contrib.auth.models import User
from django.db.models import CASCADE
from django.db import models

# Create your models here.
class Relation(models.Model):
    from_user=models.ForeignKey(User,on_delete=CASCADE,related_name='followers')
    to_user=models.ForeignKey(User,on_delete=CASCADE,related_name='following')

    def __str__(self):
        return f'{self.from_user} is following {self.to_user}'