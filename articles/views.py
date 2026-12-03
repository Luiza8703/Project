from django.shortcuts import render, redirect, get_object_or_404
from .models import Article
from .form import ArrticleForm

def article_list(request):
    articles = Article.objects.order_by('-created_at')
    return render(request, 'articles/list.html', {'articles': articles})

def article_create(request):
    if request.method == 'POST':
        form = ArrticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('article_list')
    else:
        form = ArrticleForm()
    return render(request, 'articles/form.html', {'form': form})

def article_edit(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        form = ArrticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            return redirect('article_list')
    else:
        form = ArrticleForm(instance=article)
    return render(request, 'articles/form.html', {'form': form, 'article': article})