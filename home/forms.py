from django import forms
from . models import Post

class UpdateCreateForm(forms.ModelForm):
    class Meta:
      model=Post
      fields=("body",)
