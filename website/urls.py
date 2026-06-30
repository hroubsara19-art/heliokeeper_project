from django.urls import path
from . import views

urlpatterns = [
    # English
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('technology/', views.technology, name='technology'),
    path('services/', views.services, name='services'),
    path('projects/', views.projects, name='projects'),
    path('contact/', views.contact, name='contact'),
    path('knowledge/', views.knowledge, name='knowledge'),

    # Arabic
    path('ar/', views.home_ar, name='home_ar'),
    path('ar/about/', views.about_ar, name='about_ar'),
    path('ar/technology/', views.technology_ar, name='technology_ar'),
    path('ar/services/', views.services_ar, name='services_ar'),
    path('ar/projects/', views.projects_ar, name='projects_ar'),
    path('ar/contact/', views.contact_ar, name='contact_ar'),
    path('ar/knowledge/', views.knowledge_ar, name='knowledge_ar'),
]