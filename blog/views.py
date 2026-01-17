from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Article, Comment
from .forms import ArticleForm, CommentForm


class ArticleListView(ListView):
    """Display list of all articles"""
    model = Article
    template_name = 'blog/article_list.html'
    context_object_name = 'articles'
    paginate_by = 10


class ArticleDetailView(DetailView):
    """Display a single article with comments"""
    model = Article
    template_name = 'blog/article_detail.html'
    context_object_name = 'article'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comment_form'] = CommentForm()
        return context


class ArticleCreateView(CreateView):
    """Create a new article"""
    model = Article
    form_class = ArticleForm
    template_name = 'blog/article_form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Article was successfully created.')
        return super().form_valid(form)


class ArticleUpdateView(UpdateView):
    """Update an existing article"""
    model = Article
    form_class = ArticleForm
    template_name = 'blog/article_form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Article was successfully updated.')
        return super().form_valid(form)


class ArticleDeleteView(DeleteView):
    """Delete an article"""
    model = Article
    template_name = 'blog/article_confirm_delete.html'
    success_url = reverse_lazy('article_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Article was successfully deleted.')
        return super().delete(request, *args, **kwargs)


def add_comment(request, pk):
    """Add a comment to an article"""
    article = get_object_or_404(Article, pk=pk)

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.article = article
            comment.save()
            messages.success(request, 'Comment added successfully.')
            return redirect('article_detail', pk=article.pk)

    return redirect('article_detail', pk=article.pk)


def delete_comment(request, article_pk, comment_pk):
    """Delete a comment"""
    comment = get_object_or_404(Comment, pk=comment_pk, article_id=article_pk)
    article_pk = comment.article.pk
    comment.delete()
    messages.success(request, 'Comment was successfully deleted.')
    return redirect('article_detail', pk=article_pk)
