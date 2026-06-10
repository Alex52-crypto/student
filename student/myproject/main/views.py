from django.shortcuts import render

def index(request):
    context = {
        'name': 'Алекс',
        'group': 'И/24/0-9',
        'language': 'Python',
        'message': 'Здравствуйте! Это мой первый проект на Django.'
    }

    return render(request, 'index.html', context)

def about(request):
    return render(request, 'about.html')