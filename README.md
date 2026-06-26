# HelioKeeper Django Website

A bilingual (Arabic/English) Django website for HelioKeeper Co., a solar energy performance preservation company.

## Features

- **Bilingual Support**: Switch between Arabic and English with a navbar button
- **Background Images**: Each page has a customizable background image
- **Responsive Design**: Mobile-friendly using Bootstrap 5
- **Dynamic Content**: Admin panel for managing projects, knowledge articles, and contact submissions
- **7 Pages**: Home, About Us, Technology, Services, Projects, Contact, Knowledge Center

## Setup Instructions

### 1. Install Dependencies

```bash
pip install django
```

### 2. Add Background Images

Replace the placeholder image files in `static/images/` with your actual images:
- `default-bg.jpg` - Default background
- `home-bg.jpg` - Home page background
- `about-bg.jpg` - About page background
- `technology-bg.jpg` - Technology page background
- `services-bg.jpg` - Services page background
- `projects-bg.jpg` - Projects page background
- `contact-bg.jpg` - Contact page background
- `knowledge-bg.jpg` - Knowledge Center page background

### 3. Compile Translations (Optional)

The translation files are already created in `locale/en/LC_MESSAGES/django.po` and `locale/ar/LC_MESSAGES/django.po`.

**For Windows users:**
1. Install gettext tools from: https://mlocati.github.io/articles/gettext-iconv-windows.html
2. Run: `python manage.py compilemessages`

**Alternative (skip compilation):**
Django will use the .po files directly in development mode.

### 4. Create超级用户

```bash
python manage.py createsuperuser
```

### 5. Run Development Server

```bash
python manage.py runserver
```

Visit: http://localhost:8000

## Admin Panel

Access the admin panel at: http://localhost:8000/admin

You can manage:
- **Projects**: Add solar energy projects with images and details
- **Knowledge Articles**: Publish news, articles, research summaries, and educational content
- **Contacts**: View contact form submissions

## Page Structure

### Home Page
- Hero section with video placeholder
- Challenge Origin section with concept map
- HelioKeeper Approach section
- Services cards
- Why HelioKeeper section
- CTA section

### About Us Page
- Our Story
- Mission
- Vision
- Founders' Message

### Technology Page
- Why Technology Matters
- HydroSwip Technology description and benefits
- Technology Roadmap

### Services Page
- Solar Performance Assessment
- Installation & Maintenance Services
- Upgrades & Optimization
- Consulting

### Projects Page
- Dynamic project listing from database
- Project cards with images, overview, and system info
- Ongoing/Completed status badges

### Contact Page
- Contact form with organization type selection
- Contact information
- Social media links

### Knowledge Center Page
- Article listing by category
- Category browsing
- Dynamic content from database

## Language Switching

Click the language button in the navbar to switch between:
- English (LTR)
- Arabic (RTL)

The website title "HelioKeeper Co." remains untranslated as requested.

## Customization

### Change Colors
Edit the CSS variables in `templates/base.html`:
```css
:root {
    --primary-color: #2c3e50;
    --secondary-color: #f39c12;
    --accent-color: #3498db;
    --light-color: #ecf0f1;
    --dark-color: #1a252f;
}
```

### Add New Translations
1. Edit the .po files in `locale/en/LC_MESSAGES/django.po` and `locale/ar/LC_MESSAGES/django.po`
2. Run `python manage.py compilemessages`

### Modify Background Images
Each template has a block for background images:
```django
{% block background_image %}{% static 'images/page-bg.jpg' %}{% endblock %}
```

## Project Structure

```
heliokeeper_project/
├── core/                 # Django project settings
├── website/              # Main app
│   ├── models.py         # Database models
│   ├── views.py          # View functions
│   ├── urls.py           # URL patterns
│   └── admin.py          # Admin configuration
├── templates/            # HTML templates
│   ├── base.html         # Base template with navbar
│   ├── home.html
│   ├── about.html
│   ├── technology.html
│   ├── services.html
│   ├── projects.html
│   ├── contact.html
│   └── knowledge.html
├── static/               # Static files
│   └── images/           # Background images
├── locale/               # Translation files
│   ├── en/
│   └── ar/
└── media/                # User-uploaded images
```

## Database Models

### Project
- title
- overview
- installed_system_info
- image
- is_ongoing (boolean)
- created_at

### KnowledgeArticle
- title
- category (news, article, research, education)
- content
- image
- created_at

### Contact
- name
- organization (choice field)
- location
- email
- phone
- message
- created_at

## Deployment Notes

Before deploying to production:
1. Set `DEBUG = False` in `core/settings.py`
2. Add your domain to `ALLOWED_HOSTS`
3. Configure a production database (PostgreSQL recommended)
4. Set up static file serving (e.g., Whitenoise, AWS S3)
5. Configure email settings for contact form notifications
6. Set a strong `SECRET_KEY`

## License

This project is proprietary to HelioKeeper Co.
