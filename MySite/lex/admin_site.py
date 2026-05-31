# lex/admin_site.py
from django.contrib.admin import AdminSite
from django.utils.translation import gettext_lazy as _


class CustomAdminSite(AdminSite):
    """
    Кастомный AdminSite с изменённым заголовком и дизайном
    Для лабораторной работы №14 (продвинутый уровень)
    """
    # Заголовок сайта (вкладка браузера)
    site_title = _('Lex - Панель управления')

    # Заголовок на странице входа и вверху каждой страницы
    site_header = _('Юридическая фирма "Lex"')

    # Индексный заголовок (на главной странице админки)
    index_title = _('Добро пожаловать в панель управления Lex')

    # URL для выхода (по умолчанию)
    logout_template = 'admin/logout.html'

    # Разрешаем доступ только авторизованным сотрудникам (is_staff)
    def has_permission(self, request):
        return request.user.is_active and request.user.is_staff


# Создаём экземпляр кастомного админ-сайта
custom_admin_site = CustomAdminSite(name='lex_admin')