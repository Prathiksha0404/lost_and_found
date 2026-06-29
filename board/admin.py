from django.contrib import admin
from .models import Category, ItemPost

admin.site.register(Category)

@admin.register(ItemPost)
class ItemPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'post_type', 'category', 'is_verified', 'date_posted')
    list_filter = ('is_verified', 'post_type', 'category')
    search_fields = ('title', 'description', 'location')
    list_editable = ('is_verified',)

