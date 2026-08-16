from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, get_object_or_404, get_list_or_404
from django.views import View
from .forms import UserRegistrationForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import redirect
from .forms import UserLoginForm
from home.models import Post
from .models import Relation
# Create your views here.

class RegisterView(View):
    form_class = UserRegistrationForm
    template_name='account/register.html'
    def dispatch(self,request,*args,**kwargs):
        if request.user.is_authenticated:
            return redirect("home:home")
        return  super().dispatch(request,*args,**kwargs)
    def get(self,request):
        form=self.form_class()
        return render(request,self.template_name,{'form':form})

    def post(self,request):
        form = self.form_class(request.POST)
        if form.is_valid():
            cd=form.cleaned_data
            User.objects.create_user(cd['username'],cd['email'],cd['password1'])
            messages.success(request,'you registered successfully','success')
            return redirect('home:home')
        return render(request,self.template_name,{'form':form})

class UserLoginView(View):
    form_class=UserLoginForm
    template_name='account/login.html'
    def setup(self, request, *args, **kwargs):
        self.next=request.GET.get('next')
        return super().setup(request,*args,**kwargs)
    def dispatch(self,request,*args,**kwargs):
        if request.user.is_authenticated:
            return redirect("home:home")
        return  super().dispatch(request,*args,**kwargs)
    def get(self,request):
        form=self.form_class
        return render(request,self.template_name,{'form':form})
    def post(self,request):
        form = self.form_class(request.POST)
        if form.is_valid():
            cd=form.cleaned_data
            user=authenticate(request,username=cd['username'],password=cd['password'])
            if user is not None:
                login(request,user)
                messages.success(request,'you logged in successfully','success')
                if self.next:
                    return redirect(self.next)
                return redirect("home:home")

            messages.error(request,'username or password is wrong','warning')
        return render(request,self.template_name,{'form':form})

class UserLogoutView(LoginRequiredMixin,View):
    def get(self,request):
        logout(request)
        messages.success(request,'you logged out successfully','success')
        return redirect('home:home')

class UserProfileView(LoginRequiredMixin,View):
    def get(self,request,user_id):
        is_following=False
        user=User.objects.get(id=user_id)
        posts=user.posts.all()
        relation = Relation.objects.filter(from_user=request.user, to_user=user).exists()
        if relation:
            is_following=True
        return render(request,'account/profile.html',{'user':user,'posts':posts,'is_following':is_following})

class UserFollowView(LoginRequiredMixin,View):
    def get(self,request,user_id):
        to_user=User.objects.get(id=user_id)
        from_user=request.user
        relation=Relation.objects.filter(from_user=from_user,to_user=to_user).exists()
        if relation:
            messages.error(request,'you already follow him/her','warning')
        else:
            Relation.objects.create(from_user=from_user, to_user=to_user)
            messages.success(request, 'you  follow him/her', 'success')
        return redirect('account:user_profile',to_user.id)

class UserUnfollowView(LoginRequiredMixin,View):
    def get(self,request,user_id):
        to_user=User.objects.get(id=user_id)
        from_user=request.user
        relation=Relation.objects.filter(from_user=from_user,to_user=to_user)
        if relation:
            Relation.objects.filter(from_user=from_user, to_user=to_user).delete()
            messages.success(request,'you unfollow him/her','success')
        else:
            messages.error(request, 'you  do not follow him/her', 'error')
        return redirect('account:user_profile',to_user.id)

