from django.shortcuts import render, redirect
from django.urls import reverse
from .models import Project, KnowledgeArticle, Contact, BackgroundImage
from django.contrib import messages


# ── helpers ────────────────────────────────────────────────────────────────

def get_background_image(page_name):
    try:
        bg = BackgroundImage.objects.get(page=page_name)
        return bg.image.url if bg.image else None
    except BackgroundImage.DoesNotExist:
        try:
            return BackgroundImage.objects.get(page='default').image.url
        except BackgroundImage.DoesNotExist:
            return None


def base_ctx(lang, active_page, bg=None, extra=None):
    """Build the common template context shared by every view.

    `active_page` is always the bare page key (e.g. 'home', 'about', ...),
    regardless of language. The matching URL name is built from it plus
    an '_ar' suffix when needed.
    """
    if lang == 'ar':
        lang_switch_url = reverse(active_page)            # → English URL
    else:
        lang_switch_url = reverse(f'{active_page}_ar')    # → Arabic URL

    ctx = {
        'lang': lang,
        'dir': 'rtl' if lang == 'ar' else 'ltr',
        'active_page': active_page,
        'lang_switch_url': lang_switch_url,
        'background_image': bg,
    }
    if extra:
        ctx.update(extra)
    return ctx


# ── English views ───────────────────────────────────────────────────────────

def home(request):
    bg = get_background_image('home')
    return render(request, 'home.html', base_ctx('en', 'home', bg))


def about(request):
    bg = get_background_image('about')
    return render(request, 'about.html', base_ctx('en', 'about', bg))


def technology(request):
    bg = get_background_image('technology')
    return render(request, 'technology.html', base_ctx('en', 'technology', bg))


def services(request):
    bg = get_background_image('services')
    return render(request, 'services.html', base_ctx('en', 'services', bg))


def projects(request):
    bg = get_background_image('projects')
    ctx = base_ctx('en', 'projects', bg, {'projects': Project.objects.all()})
    return render(request, 'projects.html', ctx)


def contact(request):
    bg = get_background_image('contact')
    if request.method == 'POST':
        Contact.objects.create(
            name=request.POST.get('name', ''),
            organization=request.POST.get('organization', ''),
            city=request.POST.get('city', ''),
            location_details=request.POST.get('location_details', ''),
            email=request.POST.get('email', ''),
            phone=request.POST.get('phone', ''),
            message=request.POST.get('message', ''),
        )
        messages.success(request, 'Thank you for contacting us! We will get back to you soon.')
    return render(request, 'contact.html', base_ctx('en', 'contact', bg))


def knowledge(request):
    bg = get_background_image('knowledge')
    ctx = base_ctx('en', 'knowledge', bg, {'articles': KnowledgeArticle.objects.all()})
    return render(request, 'knowledge.html', ctx)


# ── Arabic views ────────────────────────────────────────────────────────────

def home_ar(request):
    bg = get_background_image('home')
    return render(request, 'home_ar.html', base_ctx('ar', 'home', bg))


def about_ar(request):
    bg = get_background_image('about')
    return render(request, 'about_ar.html', base_ctx('ar', 'about', bg))


def technology_ar(request):
    bg = get_background_image('technology')
    return render(request, 'technology_ar.html', base_ctx('ar', 'technology', bg))


def services_ar(request):
    bg = get_background_image('services')
    return render(request, 'services_ar.html', base_ctx('ar', 'services', bg))


def projects_ar(request):
    bg = get_background_image('projects')
    ctx = base_ctx('ar', 'projects', bg, {'projects': Project.objects.all()})
    return render(request, 'projects_ar.html', ctx)


def contact_ar(request):
    bg = get_background_image('contact')
    if request.method == 'POST':
        Contact.objects.create(
            name=request.POST.get('name', ''),
            organization=request.POST.get('organization', ''),
            city=request.POST.get('city', ''),
            location_details=request.POST.get('location_details', ''),
            email=request.POST.get('email', ''),
            phone=request.POST.get('phone', ''),
            message=request.POST.get('message', ''),
        )
        messages.success(request, 'شكراً لتواصلك معنا! سنعود إليك قريباً.')
    return render(request, 'contact_ar.html', base_ctx('ar', 'contact', bg))


def knowledge_ar(request):
    bg = get_background_image('knowledge')
    ctx = base_ctx('ar', 'knowledge', bg, {'articles': KnowledgeArticle.objects.all()})
    return render(request, 'knowledge_ar.html', ctx)