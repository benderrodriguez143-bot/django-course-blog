from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render, redirect
from datetime import datetime
from .models import Person, Tasks, Article
from .forms import FeedbackForm, CustomUserCreationForm


def hello(request):
    context = {
        'name': 'Jubei',
        'date': datetime.now().strftime('%d.%m.%Y %H:%M')
    }

    return render(request, 'pages/index.html', context)


def shopping(request):
    items = [
        {'name': 'beer', 'important': False},
        {'name': 'tvorog', 'important': True},
        {'name': 'eggs', 'important': True},
        {'name': 'Cola', 'important': False},
    ]

    return render(request, 'pages/shopping.html', {'items': items})


def friends(request):
    people = Person.objects.filter(age__gt=25)
    return render(request, 'pages/friends.html', {'people': people})


def tasks(request):
    taskss = Tasks.objects.all()
    return render(request, 'pages/tasks.html', {'tasks': taskss})


def blog(request):
    content = Article.objects.all()
    return render(request, 'pages/blog.html', {'content': content})


def feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()  # Сохраняем в базу данных
            return redirect('feedback_success')  # Перенаправляем на страницу успеха
    else:
        form = FeedbackForm()
    return render(request, 'pages/feedback.html', {'form': form})


def feedback_success(request):
    return render(request, 'pages/feedback_success.html')


def register(request):
    if request.method == 'POST':
        # Если данные были отправлены, проверяем их
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            # После успешной регистрации перенаправляем на страницу входа
            return redirect('login')
    else:
        # Если пользователь просто открыл страницу, показываем пустую форму
        form = CustomUserCreationForm()

    return render(request, 'pages/register.html', {'form': form})