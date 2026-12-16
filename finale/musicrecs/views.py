from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from .models import song_input, mood
from django.db.models import Count

def song(request):
   return HttpResponse("What would you like to add today?")

def moodsong_json(request):
   data = list(song_input.objects.values())
   return JsonResponse(data, safe=False)


def songs_chart(request):
    rows = (
        song.objects
        .values("songAdded", "moodCategory", "dateAdded")
        .order_by("dateAdded")
    )
    chart_data = {
        "labels": [row["song"].isoformat() for row in rows],
    }
    return render(request, "songs_chart.html", {"chart_data": chart_data})

