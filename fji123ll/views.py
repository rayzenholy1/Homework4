from django.shortcuts import render
from datetime import datetime

def song_view(request):
    lang = request.GET.get('lang', 'en')
    
    songs = {
        'en': 'This is a line from a famous song',
        'fr': 'Ceci est une ligne d\'une chanson célèbre',
        'de': 'Dies ist eine Zeile aus einem berühmten Lied',
        'es': 'Esta es una línea de una canción famosa'
    }
    
    context = {'text': songs.get(lang, songs['en'])}
    return render(request, 'song.html', context)

def song_lang(request, lang):
    songs = {
        'en': 'This is a line from a famous song',
        'fr': 'Ceci est une ligne d\'une chanson célèbre',
        'de': 'Dies ist eine Zeile aus einem berühmten Lied',
        'es': 'Esta es una línea de una canción famosa'
    }
    
    context = {'text': songs.get(lang, songs['en'])}
    return render(request, 'song.html', context)

def cars_home(request):
    return render(request, 'cars/home.html')

def toyota(request):
    return render(request, 'cars/toyota.html')

def honda(request):
    return render(request, 'cars/honda.html')

def renault(request):
    return render(request, 'cars/renault.html')

def day_of_week(request):
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    today = datetime.now().weekday()
    day_name = days[today]
    
    colors = {
        0: '#FFB6C1',
        1: '#87CEEB',
        2: '#98FB98',
        3: '#FFD700',
        4: '#FFA500',
        5: '#DDA0DD',
        6: '#F0E68C'
    }
    
    context = {'day': day_name, 'color': colors[today]}
    return render(request, 'day.html', context)

def headphones(request):
    model = request.GET.get('model', '').lower()
    
    phones = {
        'budslive': {'name': 'Samsung Galaxy Buds Live', 'price': '$150', 'desc': 'True wireless earbuds with active noise cancellation'},
        'airpods': {'name': 'Apple AirPods', 'price': '$129', 'desc': 'Wireless earbuds with Siri integration'}
    }
    
    info = phones.get(model)
    context = {'model': model, 'info': info}
    return render(request, 'headphones.html', context)
