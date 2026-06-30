from django.db import models
from django.utils.translation import gettext_lazy as _

class BackgroundImage(models.Model):
    PAGE_CHOICES = [
        ('home', _('Home')),
        ('about', _('About Us')),
        ('technology', _('Technology')),
        ('services', _('Services')),
        ('projects', _('Projects')),
        ('contact', _('Contact')),
        ('knowledge', _('Knowledge Center')),
        ('default', _('Default')),
    ]
    
    page = models.CharField(max_length=20, choices=PAGE_CHOICES, unique=True, verbose_name=_('Page'))
    image = models.ImageField(upload_to='backgrounds/', verbose_name=_('Background Image'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Created At'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('Updated At'))
    
    class Meta:
        verbose_name = _('Background Image')
        verbose_name_plural = _('Background Images')
        ordering = ['page']
    
    def __str__(self):
        return self.get_page_display()

class Project(models.Model):
    title = models.CharField(max_length=200, verbose_name=_('Title'))
    overview = models.TextField(verbose_name=_('Overview'))
    installed_system_info = models.TextField(verbose_name=_('Installed System Info'))
    image = models.ImageField(upload_to='projects/', verbose_name=_('Image'))
    is_ongoing = models.BooleanField(default=False, verbose_name=_('Is Ongoing'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Created At'))
    
    class Meta:
        verbose_name = _('Project')
        verbose_name_plural = _('Projects')
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title

class KnowledgeArticle(models.Model):
    CATEGORY_CHOICES = [
        ('news', _('News & Updates')),
        ('article', _('Article')),
        ('research', _('Research Summary')),
        ('education', _('Educational Content')),
    ]
    
    title = models.CharField(max_length=200, verbose_name=_('Title'))
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, verbose_name=_('Category'))
    content = models.TextField(verbose_name=_('Content'))
    image = models.ImageField(upload_to='knowledge/', blank=True, null=True, verbose_name=_('Image'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Created At'))
    
    class Meta:
        verbose_name = _('Knowledge Article')
        verbose_name_plural = _('Knowledge Articles')
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title

class Contact(models.Model):
    ORGANIZATION_CHOICES = [
        ('house', _('House')),
        ('residential_building', _('Residential Building')),
        ('company', _('Company')),
        ('factory', _('Factory')),
        ('solar_power_plant', _('Solar Power Plant')),
        ('other', _('Other')),
    ]

    CITY_CHOICES = [
        ('hebron', _('Hebron')),
        ('ramallah', _('Ramallah')),
        ('bethlehem', _('Bethlehem')),
        ('nablus', _('Nablus')),
        ('jenin', _('Jenin')),
        ('tulkarm', _('Tulkarm')),
        ('qalqilya', _('Qalqilya')),
        ('salfit', _('Salfit')),
        ('jericho', _('Jericho')),
        ('jerusalem', _('Jerusalem')),
        ('tubas', _('Tubas')),
        ('other', _('Other')),
    ]

    name = models.CharField(max_length=200, verbose_name=_('Name'))
    organization = models.CharField(max_length=50, choices=ORGANIZATION_CHOICES, verbose_name=_('Organization'))
    city = models.CharField(max_length=50, choices=CITY_CHOICES, verbose_name=_('City'))
    location_details = models.TextField(blank=True, verbose_name=_('Location Details'))
    email = models.EmailField(blank=True, verbose_name=_('Email'))
    phone = models.CharField(max_length=20, verbose_name=_('Phone'))
    message = models.TextField(verbose_name=_('Message'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Created At'))

    class Meta:
        verbose_name = _('Contact')
        verbose_name_plural = _('Contacts')
        ordering = ['-created_at']

    def __str__(self):
        return self.name
