from django.contrib import admin
from .models import Post
# Register your models here.
from .models import Comment

class PostAdmin(admin.ModelAdmin):
    list_display=('user','slug','updated','id')
    search_fields = ('slug',)
    list_filter = ('updated',)
    prepopulated_fields = {'slug':('body',)}
    raw_id_fields = ('user',)

admin.site.register(Post,PostAdmin)
class CommentAdmin(admin.ModelAdmin):
   list_display = ('user', 'body','is_reply','id')
   search_fields = ('body',)
   list_filter = ('created',)
   raw_id_fields = ('user',)
admin.site.register(Comment,CommentAdmin)