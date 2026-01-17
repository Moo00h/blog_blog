from django import forms
from .models import Article, Comment


class ArticleForm(forms.ModelForm):
    """Form for creating and editing articles"""

    class Meta:
        model = Article
        fields = ['title', 'body']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter article title'
            }),
            'body': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': 'Write your article content here...'
            }),
        }


class CommentForm(forms.ModelForm):
    """Form for creating comments"""

    class Meta:
        model = Comment
        fields = ['commenter', 'body']
        widgets = {
            'commenter': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your name'
            }),
            'body': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Write your comment...'
            }),
        }
        labels = {
            'commenter': 'Your Name',
            'body': 'Comment',
        }
