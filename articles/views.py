from django.views.generic import ListView
from .models import Article

class NewsListView(ListView):
    model = Article
    template_name = 'articles/news.html'
    context_object_name = 'articles'   # в шаблоне будут и articles, и object_list

    def get_queryset(self):
        return Article.objects.all().prefetch_related('scopes__tag')
