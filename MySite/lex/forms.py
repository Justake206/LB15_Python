# lex/forms.py
from django import forms
from captcha.fields import CaptchaField
from .models import News, PracticeArea


class NewsForm(forms.ModelForm):
    """
    Форма для добавления и редактирования новости.
    """

    class Meta:
        model = News
        fields = ['title', 'content', 'category', 'is_published', 'photo']

        labels = {
            'title': 'Заголовок новости',
            'content': 'Содержание новости',
            'category': 'Категория',
            'is_published': 'Опубликовано',
            'photo': 'Изображение',
        }

        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 10}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'is_published': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }


class ContactForm(forms.Form):
    """
    Форма обратной связи с капчей (для лабораторной работы №15)
    """
    name = forms.CharField(
        max_length=100,
        label='Ваше имя',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите ваше имя'})
    )
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'example@mail.ru'})
    )
    message = forms.CharField(
        label='Сообщение',
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Введите ваше сообщение'})
    )
    captcha = CaptchaField(label='Введите код с картинки')