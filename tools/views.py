from django.shortcuts import render
from .models import Tool


def tool_list(request):
    query = request.GET.get('q')

    if query:
        tools = Tool.objects.filter(name__icontains=query)
    else:
        tools = Tool.objects.all()

    return render(request, 'tools/tool_list.html', {
        'tools': tools,
        'query': query
    })


def tool_detail(request, pk):
    tool = Tool.objects.get(id=pk)
    news_articles = tool.news_articles.all()

    return render(request, 'tools/tool_detail.html', {
        'tool': tool,
        'news_articles': news_articles
    })