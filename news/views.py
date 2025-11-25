from django.shortcuts import render, get_object_or_404
from .models import News

def news_list(request):
    news = News.objects.all().order_by('-created_at')
    return render(request, 'news/news_list.html', {'news': news})

def news_detail(request, pk):
    item = get_object_or_404(News, pk=pk)
    return render(request, 'news/news_detail.html', {'item': item})

