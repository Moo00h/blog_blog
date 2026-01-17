# Blog Web Application - Setup Guide

A modern, full-featured blog application built with Django (Python) following best practices.

## Features

- ✨ Create, read, update, and delete blog articles
- 💬 Comment system for reader engagement
- 📱 Responsive design with clean UI
- ✅ Form validations for data integrity
- 🎨 Professional styling with custom CSS
- 🔄 RESTful routing architecture
- 📝 Flash messages for user feedback

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Virtual environment (recommended)

## Installation

1. Create and activate a virtual environment:
```bash
# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run database migrations:
```bash
python manage.py migrate
```

4. (Optional) Create a superuser for admin access:
```bash
python manage.py createsuperuser
```

5. (Optional) Seed the database with sample data:
```bash
python manage.py seed_data
```

## Running the Application

Start the Django development server:
```bash
python manage.py runserver
```

Visit `http://localhost:8000` in your web browser.

### Admin Panel

Access the admin interface at `http://localhost:8000/admin` using your superuser credentials.

## Application Structure

### Models
- **Article**: Main blog post model with title and body
  - Validates presence of title (3-100 characters)
  - Validates presence of body (minimum 10 characters)
  - Has many comments (cascading delete)

- **Comment**: Reader comments on articles
  - Validates presence of commenter name
  - Validates presence of body (minimum 5 characters)
  - Belongs to article

### Views
- **Class-Based Views**: ArticleListView, ArticleDetailView, ArticleCreateView, ArticleUpdateView, ArticleDeleteView
- **Function-Based Views**: add_comment, delete_comment
- Uses Django's generic views for clean, reusable code

### Templates
- Base template with container and message display
- Articles: list, detail, form, confirm delete templates
- Uses Django template inheritance for DRY code
- Clean, modern UI with professional styling

### Forms
- **ArticleForm**: ModelForm for creating/editing articles with custom widgets
- **CommentForm**: ModelForm for adding comments with validation

### URL Patterns
```python
# Main URLs
path('', ArticleListView)                    # List all articles
path('article/<int:pk>/', ArticleDetailView) # Article detail
path('article/new/', ArticleCreateView)      # Create article
path('article/<int:pk>/edit/', ArticleUpdateView)    # Edit article
path('article/<int:pk>/delete/', ArticleDeleteView)  # Delete article
path('article/<int:pk>/comment/', add_comment)       # Add comment
path('article/<int:article_pk>/comment/<int:comment_pk>/delete/', delete_comment)  # Delete comment
```

## Best Practices Implemented

1. **MVT Architecture**: Clear separation of Models, Views, and Templates
2. **RESTful Design**: Standard CRUD operations with proper HTTP verbs
3. **Validations**: Data integrity at the model level with Django validators
4. **Class-Based Views**: Reusable, DRY view logic
5. **Template Inheritance**: Shared base template for consistency
6. **Django Forms**: Built-in validation, CSRF protection, and clean data handling
7. **Messages Framework**: Flash messages for user feedback
8. **Admin Interface**: Built-in content management system
9. **Security**: CSRF protection, SQL injection prevention, XSS protection
10. **Database Indexing**: Foreign key indexes for optimal performance

## Usage

### Creating Articles
1. Click "New Article" button
2. Fill in title and body
3. Submit the form

### Managing Articles
- View all articles on the home page
- Click article title to read full content
- Edit or delete articles using action buttons

### Adding Comments
1. Navigate to an article
2. Scroll to the comments section
3. Fill in your name and comment
4. Submit

### Deleting Comments
- Click the "Delete" button next to any comment

## Database Schema

### Articles Table
- id (primary key)
- title (string)
- body (text)
- created_at (datetime)
- updated_at (datetime)

### Comments Table
- id (primary key)
- commenter (string)
- body (text)
- article_id (foreign key)
- created_at (datetime)
- updated_at (datetime)

## Development

The application follows Django conventions and best practices:
- Models in `blog/models.py`
- Views in `blog/views.py`
- Templates in `templates/blog/`
- Forms in `blog/forms.py`
- URL patterns in `blog/urls.py`
- Static files in `static/`
- Migrations in `blog/migrations/`

### Project Structure
```
blog_blog/
├── blog/                    # Main app
│   ├── management/          # Custom commands
│   ├── migrations/          # Database migrations
│   ├── admin.py            # Admin configuration
│   ├── forms.py            # Django forms
│   ├── models.py           # Data models
│   ├── urls.py             # App URLs
│   └── views.py            # View logic
├── blog_project/            # Project settings
│   ├── settings.py         # Configuration
│   ├── urls.py             # Main URLs
│   ├── wsgi.py            # WSGI config
│   └── asgi.py            # ASGI config
├── templates/               # HTML templates
├── static/                  # CSS, JS, images
├── manage.py               # Django CLI
└── requirements.txt        # Dependencies
```

## Testing

Run tests with:
```bash
python manage.py test
```

## Production Deployment

For production deployment:
1. Set up a production database (PostgreSQL recommended)
2. Update `DATABASES` in `settings.py`
3. Set `DEBUG = False` in settings
4. Configure `ALLOWED_HOSTS`
5. Set a secure `SECRET_KEY`
6. Collect static files: `python manage.py collectstatic`
7. Run migrations: `python manage.py migrate`
8. Use a production server (Gunicorn, uWSGI)
9. Set up a reverse proxy (Nginx, Apache)

## License

Open source - feel free to use and modify for your projects.
