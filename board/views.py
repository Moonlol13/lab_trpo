from django.shortcuts import render


def index(request):
    context = {
        'page_title': 'Главная страница',
        'param': 'яблоко',
        'active_section': 'home',
    }
    return render(request, 'base.html', context)


def news(request):
    context = {
        'page_title': 'Новости',
        'text': 'Здесь будут новости',
        'param': 'свежие новости портала',
        'active_section': 'news',
    }
    return render(request, 'news.html', context)


def bullet(request):
    context = {
        'page_title': 'Объявления',
        'text': 'Здесь будут объявления',
        'param': 'актуальные объявления',
        'active_section': 'bullet',
    }
    return render(request, 'bullet.html', context)


def resp(request):
    context = {
        'page_title': 'Отклики',
        'text': 'Здесь будут отклики',
        'param': 'новые отклики пользователей',
        'active_section': 'resp',
    }
    return render(request, 'resp.html', context)
