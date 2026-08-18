from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.api import success
from django.shortcuts import render, redirect
from django.utils.text import slugify
from django.views import View
from .forms import UpdateCreateForm, CommentForm,CommentReplyForm
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from . models import Post
from django.contrib import messages
from .models import  Comment

# Create your views here.
class HomeView(View):
    def get(self,request):
        posts=Post.objects.all()
        return render(request,"home/index.html",{'posts':posts})


class PostDetail(View):
    form_class=CommentForm
    form_class_reply=CommentReplyForm
    def setup(self, request, *args, **kwargs):
        self.post_instance=Post.objects.get(id=kwargs['post_id'],slug=kwargs['post_slug'])
        return super().setup(request,args,kwargs)
    def get(self,request,post_id,post_slug):
        post=self.post_instance
        comments=post.pcomments.filter(is_reply=False)
        form=self.form_class()
        return render(request,'home/detail.html',{'post':post,'comments':comments,'form':form,'reply_form':self.form_class_reply})
    @method_decorator(login_required)
    def post(self,request,post_id,post_slug):
        post = self.post_instance
        comments = post.pcomments.filter(is_reply=False)
        form=self.form_class(request.POST)
        if form.is_valid():
            new_comment=form.save(commit=False)
            cd=form.cleaned_data
            new_comment.user=request.user
            new_comment.slug=slugify(cd['body'][:30])
            new_comment.post=self.post_instance
            new_comment.save()
            messages.success(request,'comment sent successfully','success')
            return redirect('home:post', self.post_instance.id, self.post_instance.slug)
        return render(request, 'home/detail.html',
                        {'post': post, 'comments': comments, 'form': form, 'reply_form': self.form_class_reply})



class PostDelete(LoginRequiredMixin,View):
    def get(self,request,post_id):
        post=Post.objects.get(id=post_id)
        if request.user.id==post.user.id:
            post.delete()
            messages.success(request,'posty deleted successfully','success')
        else:
            messages.error(request,"do not have permission to delete the post",'error')
        return redirect('home:home')

class PostUpdate(LoginRequiredMixin,View):
    form_class=UpdateCreateForm
    def setup(self, request, *args, **kwargs):
        self.post_instance =Post.objects.get(id=kwargs['post_id'])
        post=self.post
        return super().setup(request,*args,**kwargs)

    def dispatch(self, request, *args, **kwargs):
        post=self.post_instance
        if request.user.id != post.user.id:
             messages.error(request,'can not update post','error')
             return redirect('home:home')
        return super().dispatch(request,*args,**kwargs)

    def get(self,request,*args,**kwargs):
       post = self.post_instance
       form=self.form_class(instance=post)
       return render(request,"home/update.html",{'form':form})

    def post(self,request,*args,**kwargs):
        post=self.post_instance
        form=self.form_class(request.POST,instance=post)
        if form.is_valid():
            new_post=form.save(commit=False)
            cd=form.cleaned_data
            new_post.slug=slugify(cd['body'][:30])
            new_post.save()
            messages.success(request,'post updated successfully','success')
        return redirect('home:home')

class PostCreate(LoginRequiredMixin,View):
    form_class = UpdateCreateForm
    def get(self,request,*args,**kwargs):
        form=self.form_class()
        return render(request,'home/create.html',{'form':form})

    def post(self,request,*args,**kwargs):
        form=self.form_class(request.POST)
        if form.is_valid():
            new_post=form.save(commit=False)
            cd=form.cleaned_data
            new_post.slug=slugify(cd['body'][:30])
            new_post.user=request.user
            new_post.save()
            messages.success(request,'add post successfully','success')
            return redirect("home:post" ,new_post.id ,new_post.slug)



class CommentReply(LoginRequiredMixin,View):
    form_class=CommentReplyForm
    def post(self,request,post_id,comment_id):
        form=self.form_class(request.POST)
        post=Post.objects.get(id=post_id)
        comment=Comment.objects.get(id=comment_id)
        comments=post.pcomments.filter(is_reply=False)
        if form.is_valid():
            reply=form.save(commit=False)
            reply.post=post
            reply.user=request.user
            reply.reply=comment
            reply.is_reply=True
            reply.save()
            messages.success(request,'your reply submitted successfully','success')
            return redirect( 'home:post', post.id, post.slug)
        return render(request, 'home/detail.html',
                      {'post': post, 'comments': comments, 'form': form, 'reply_form': self.form_class})


