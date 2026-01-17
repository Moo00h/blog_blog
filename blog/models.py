from django.db import models
from django.core.validators import MinLengthValidator
from django.urls import reverse


class Article(models.Model):
    """Blog article model"""
    title = models.CharField(
        max_length=100,
        validators=[MinLengthValidator(3)],
        help_text='Enter article title (3-100 characters)'
    )
    body = models.TextField(
        validators=[MinLengthValidator(10)],
        help_text='Enter article content (minimum 10 characters)'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Article'
        verbose_name_plural = 'Articles'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('article_detail', kwargs={'pk': self.pk})


class Comment(models.Model):
    """Comment model for articles"""
    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    commenter = models.CharField(
        max_length=100,
        help_text='Your name'
    )
    body = models.TextField(
        validators=[MinLengthValidator(5)],
        help_text='Enter your comment (minimum 5 characters)'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['created_at']
        verbose_name = 'Comment'
        verbose_name_plural = 'Comments'

    def __str__(self):
        return f'Comment by {self.commenter} on {self.article.title}'
