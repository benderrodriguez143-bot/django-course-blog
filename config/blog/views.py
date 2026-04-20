from django.shortcuts import render, get_object_or_404, redirect
from .models import Article, Category, Author, Comment
from .forms import ArticleForm, CommentForm
from django.views.generic.edit import UpdateView, DeleteView
from django.urls import reverse_lazy

def article_list(request):
    articles = Article.objects.all().order_by('-created_at')
    return render(request, 'blog/article_list.html', {'articles': articles})


def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    comments = article.comments.all()  # Через related_name

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.article = article
            comment.save()
            return redirect('article_detail', pk=article.pk)
    else:
        form = CommentForm()


    return render(request, 'blog/article_detail.html', {
        'article': article,
        'comments': comments,
        'form': form,
    })


def category_articles(request, category_id):
    category = get_object_or_404(Category, pk=category_id)
    articles = category.articles.all().order_by('-created_at')
    return render(request, 'blog/category_articles.html', {'category': category, 'articles': articles})


def author_articles(request, author_id):
    author = get_object_or_404(Author, pk=author_id)
    articles = author.articles.all().order_by('-created_at')
    return render(request, 'blog/author.html', {'author': author, 'articles': articles})


def search_articles(request):
    query = request.GET.get('q', '')  # Получаем параметр 'q' из URL, если нет - пустая строка
    results = []
    if query:
        results = Article.objects.filter(title__icontains=query)
    return render(request, 'blog/search.html', {'query': query, 'results': results})


def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            article = form.save()
            return redirect('article_detail', pk=article.pk)
    else:
        form = ArticleForm()
    return render(request, 'blog/article_form.html', {'form': form})


class ArticleUpdateView(UpdateView):
    model = Article
    form_class = ArticleForm
    template_name = 'blog/article_form.html'


class ArticleDeleteView(DeleteView):
    model = Article
    template_name = 'blog/article_confirm_delete.html'
    success_url = reverse_lazy('article_list')


