from django.test import TestCase
from  models import song_input
from django.db.models import Count
import pytest 
@pytest.mark.django_db
def test_song_date():
    song_input.objects.create(dateAdded='12-23/26', songAdded = 'White Christmas', moodCategory = 'Holiday')
    assert song_input.objects.count() == 1
@pytest.mark.django_db
def test_chart_view(load):
    response = load.get("/chart/")
    assert response.status.code == 200
@pytest.mark.django_db
def test_excel_export(file): 
    response = file.get("/export/")
    assert response.status.code ==200
    assert ".xlsx" in response["Content-Disposition"]

