from django.contrib import admin
from .models import Project, KnowledgeArticle, Contact, BackgroundImage

@admin.register(BackgroundImage)
class BackgroundImageAdmin(admin.ModelAdmin):
    list_display = ['page', 'image', 'updated_at']
    list_filter = ['page', 'updated_at']
    search_fields = ['page']

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_ongoing', 'created_at']
    list_filter = ['is_ongoing', 'created_at']
    search_fields = ['title', 'overview']

@admin.register(KnowledgeArticle)
class KnowledgeArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['title', 'content']

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'organization', 'email', 'created_at']
    list_filter = ['organization', 'created_at']
    search_fields = ['name', 'email', 'message']
