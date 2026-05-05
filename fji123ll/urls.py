from django.urls import path
from . import views

urlpatterns = [
    path('', views.song_view, name='song'),
    path('fr', views.song_lang, {'lang': 'fr'}, name='song_fr'),
    path('de', views.song_lang, {'lang': 'de'}, name='song_de'),
    path('es', views.song_lang, {'lang': 'es'}, name='song_es'),
    path('cars', views.cars_home, name='cars_home'),
    path('cars/toyota', views.toyota, name='toyota'),
    path('cars/honda', views.honda, name='honda'),
    path('cars/renault', views.renault, name='renault'),
    path('day', views.day_of_week, name='day'),
    path('phones', views.headphones, name='phones'),
]
