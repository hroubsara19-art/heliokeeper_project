from django.shortcuts import render
from django.utils.translation import gettext as _, activate
from .models import Project, KnowledgeArticle, Contact, BackgroundImage
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages

def get_background_image(page_name):
    try:
        bg = BackgroundImage.objects.get(page=page_name)
        return bg.image.url if bg.image else None
    except BackgroundImage.DoesNotExist:
        try:
            default_bg = BackgroundImage.objects.get(page='default')
            return default_bg.image.url if default_bg.image else '/static/images/default-bg.jpg'
        except BackgroundImage.DoesNotExist:
            return '/static/images/default-bg.jpg'

def home(request):
    background_image = get_background_image('home')
    return render(request, 'home.html', {'background_image': background_image})

def about(request):
    background_image = get_background_image('about')
    return render(request, 'about.html', {'background_image': background_image})

def technology(request):
    background_image = get_background_image('technology')
    return render(request, 'technology.html', {'background_image': background_image})

def services(request):
    background_image = get_background_image('services')
    return render(request, 'services.html', {'background_image': background_image})

def projects(request):
    projects_list = Project.objects.all()
    background_image = get_background_image('projects')
    return render(request, 'projects.html', {'projects': projects_list, 'background_image': background_image})

def contact(request):
    background_image = get_background_image('contact')
    if request.method == 'POST':
        name = request.POST.get('name')
        organization = request.POST.get('organization')
        location = request.POST.get('location')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        
        contact = Contact.objects.create(
            name=name,
            organization=organization,
            location=location,
            email=email,
            phone=phone,
            message=message
        )
        
        messages.success(request, _('Thank you for contacting us! We will get back to you soon.'))
        return render(request, 'contact.html', {'background_image': background_image})
    
    return render(request, 'contact.html', {'background_image': background_image})

def knowledge(request):
    articles = KnowledgeArticle.objects.all()
    background_image = get_background_image('knowledge')
    return render(request, 'knowledge.html', {'articles': articles, 'background_image': background_image})
