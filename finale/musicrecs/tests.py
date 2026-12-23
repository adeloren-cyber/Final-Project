from django.test import TestCase
from  models import song_input, mood
from views import export, songs_chart
from django.db.models import Count


def test_song_date():
    assert song_input.length == 3 

def chart_test():
    assert songs_chart("count") == Count("id")

def excel_export(): 
    assert export.type == '.xlsx'

# Create your tests here.
