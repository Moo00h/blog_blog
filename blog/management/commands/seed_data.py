from django.core.management.base import BaseCommand
from blog.models import Article, Comment


class Command(BaseCommand):
    help = 'Seeds the database with sample blog articles and comments'

    def handle(self, *args, **kwargs):
        # Clear existing data
        self.stdout.write('Clearing existing data...')
        Comment.objects.all().delete()
        Article.objects.all().delete()

        # Create sample articles
        self.stdout.write('Creating sample articles...')

        article1 = Article.objects.create(
            title='Welcome to My Blog',
            body='''Welcome to my awesome blog! This is the first post to get things started.

I'm excited to share my thoughts, ideas, and experiences with you all. This blog will cover a variety of topics including technology, programming, and general life musings.

Feel free to leave comments and engage with the content. I'd love to hear your thoughts!

Stay tuned for more posts coming soon!'''
        )

        article2 = Article.objects.create(
            title='Getting Started with Django',
            body='''Django is an amazing web framework that makes building web applications fun and productive.

In this post, I'll share some of my favorite aspects of Django:

1. Batteries Included - Django comes with everything you need out of the box
2. MVT Architecture - Clean separation of concerns with Models, Views, and Templates
3. Django ORM - Elegant database interactions with Python code
4. Admin Interface - Automatic admin panel for managing your data
5. Large Community - Tons of packages and resources available

If you're new to Django, I highly recommend checking out the official Django documentation. It's comprehensive and well-written.

Happy coding!'''
        )

        article3 = Article.objects.create(
            title='Best Practices for Web Development',
            body='''After years of web development, I've learned several best practices that I'd like to share:

1. Write clean, readable code - Your future self will thank you
2. Test your code - Automated tests save time and prevent bugs
3. Use version control - Git is essential for modern development
4. Security first - Always validate and sanitize user input
5. Responsive design - Make sure your site works on all devices
6. Performance matters - Optimize images, minimize requests, use caching
7. Accessibility - Make your site usable for everyone
8. Documentation - Comment your code and write good README files

These practices have served me well and I hope they help you too!'''
        )

        # Create sample comments
        self.stdout.write('Creating sample comments...')

        Comment.objects.create(
            article=article1,
            commenter='Jane Smith',
            body='Great first post! Looking forward to reading more from you.'
        )

        Comment.objects.create(
            article=article1,
            commenter='John Doe',
            body="Welcome to the blogging world! Excited to see what topics you'll cover."
        )

        Comment.objects.create(
            article=article2,
            commenter='Django Developer',
            body='Django is indeed awesome! The official documentation is my go-to resource when learning new features.'
        )

        Comment.objects.create(
            article=article3,
            commenter='Web Dev Student',
            body='Thanks for sharing these best practices. As a beginner, this is really helpful!'
        )

        Comment.objects.create(
            article=article3,
            commenter='Senior Developer',
            body="All excellent points! I'd also add: never stop learning and stay curious."
        )

        article_count = Article.objects.count()
        comment_count = Comment.objects.count()

        self.stdout.write(self.style.SUCCESS(f'Created {article_count} articles'))
        self.stdout.write(self.style.SUCCESS(f'Created {comment_count} comments'))
        self.stdout.write(self.style.SUCCESS('Seed data loaded successfully!'))
