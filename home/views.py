from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.api import success
from django.shortcuts import render, redirect
from django.views import View
from . models import Post
from django.contrib import messages
# Create your views here.
class HomeView(View):
    def get(self,request):
        posts=Post.objects.all()
        return render(request,"home/index.html",{'posts':posts})


class PostDetail(View):
    def get(self,request,post_id,post_slug):
        post=Post.objects.get(id=post_id,slug=post_slug)
        return render(request,'home/detail.html',{'post':post})

class PostDelete(LoginRequiredMixin,View):
    def get(self,request,post_id):
        post=Post.objects.get(id=post_id)
        if request.user.id==post.user.id:
            post.delete()
            messages.success(request,'posty deleted successfully','success')
        else:
            messages.error(request,"do not have permission to delete the post",'error')
        return redirect('home:home')
