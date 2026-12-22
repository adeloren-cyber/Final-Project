from django.urls import path
from . import views

urlpatterns = [
   path("", views.song, name="song"),
   path("moodsong/", views.moodsong_json, name="moodsong_json"),
   path("chart/", views.songs_chart, name="songs_chart"),
]
