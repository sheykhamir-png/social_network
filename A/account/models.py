
from django.db import models
from django.contrib.auth.models import User
from django.db.models import CASCADE


# Create your models here.
class Relation(models.Model):
    from_user=models.ForeignKey(User,on_delete=CASCADE,related_name='following')
    to_user=models.ForeignKey(User,on_delete=CASCADE,related_name='followers')
    created=models.DateTimeField(auto_now_add=True,null=True)
    def __str__(self):
        return f'{self.from_user} is following {self.to_user}'


