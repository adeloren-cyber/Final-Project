from django.test import TestCase
from  musicrecs.models import song_input
from django.db.models import Count
import pytest 
@pytest.mark.django_db
def test_song_date():
    song_input.objects.create(dateAdded='12-23/26', songAdded = 'White Christmas', moodCategory = 'Holiday')
    assert song_input.objects.count() == 1
@pytest.mark.django_db
def test_chart_view(client):
    response = client.get("/chart/")
    assert response.status_code == 200
@pytest.mark.django_db
def test_excel_export(client): 
    response = client.get("/export/")
    assert response.status_code ==200
    assert ".xlsx" in response["Content-Disposition"]

