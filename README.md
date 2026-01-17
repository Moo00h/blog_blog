# My Awesome Blog

A full-featured blog web application built with Django (Python) following best practices.

## Features

- Create, read, update, and delete blog articles
- Comment system for reader engagement
- Clean and responsive UI
- Form validations with Django forms
- RESTful URL patterns
- Built-in admin interface
- Class-based views for clean code organization

## Quick Start

```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser (optional, for admin access)
python manage.py createsuperuser

# Load sample data
python manage.py seed_data

# Start development server
python manage.py runserver
```

Visit http://localhost:8000 to see your blog!

## Admin Panel

Access the admin panel at http://localhost:8000/admin to manage articles and comments through Django's built-in admin interface.

## Technology Stack

- Django 4.2.9
- SQLite (development database)
- Class-based views
- Django template language
- CSS3 for styling