from django import forms
from . models import Post
from . models import Comment
class UpdateCreateForm(forms.ModelForm):
    class Meta:
      model=Post
      fields=("body",)

class CommentForm(forms.ModelForm):
    class Meta:
        model=Comment
        fields=('body',)

class CommentReplyForm(forms.ModelForm):
    class Meta:
        model=Comment
        fields=('body',)
