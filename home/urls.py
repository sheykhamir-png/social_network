from django.urls import path
from . import views
app_name='home'
urlpatterns=[path('',views.HomeView.as_view(), name="home"),
 path('post/<int:post_id>/<slug:post_slug>/',views.PostDetail.as_view(), name="post"),
 path('post/delete/<int:post_id>/',views.PostDelete.as_view(), name="delete"),
 path('post/update/<int:post_id>/',views.PostUpdate.as_view(), name="update"),
 path('post/create/',views.PostCreate.as_view(), name="create"),
 path('reply/<int:post_id>/<int:comment_id>/',views.PostAddReplyView.as_view(), name="add_reply"),
             ]