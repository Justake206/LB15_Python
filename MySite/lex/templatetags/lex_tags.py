# lex/templatetags/lex_tags.py
from django import template
from django.core.cache import cache
from ..models import PracticeArea, News

register = template.Library()


# --------------------------------------------
# ПРОСТОЙ ТЕГ (simple_tag)
# --------------------------------------------

@register.simple_tag(name='get_categories')
def get_categories():
    return PracticeArea.objects.all().order_by('name')


@register.simple_tag(name='get_news_count')
def get_news_count():
    return News.objects.filter(is_published=True).count()


# --------------------------------------------
# ТЕГ ВКЛЮЧЕНИЯ (inclusion_tag) С НИЗКОУРОВНЕВЫМ КЭШИРОВАНИЕМ
# --------------------------------------------

@register.inclusion_tag('inc/_categories_sidebar.html', name='show_categories')
def show_categories(arg1='Все категории', arg2=''):
    """
    Тег включения с низкоуровневым кэшированием (ЛБ15)
    """
    cache_key = 'all_categories'
    categories = cache.get(cache_key)

    if categories is None:
        categories = PracticeArea.objects.all().order_by('name')
        cache.set(cache_key, categories, 300)  # Кэш на 5 минут

    return {
        'categories': categories,
        'arg1': arg1,
        'arg2': arg2
    }


@register.inclusion_tag('inc/_latest_news.html', name='show_latest_news')
def show_latest_news(count=3):
    latest_news = News.objects.filter(is_published=True).order_by('-created_at')[:count]
    return {'latest_news': latest_news}