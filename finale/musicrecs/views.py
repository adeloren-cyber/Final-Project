from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from .models import song_input, mood
from django.db.models import Count
from openpyxl import Workbook


def song(request):
   return HttpResponse("What would you like to add today?")

def moodsong_json(request):
   data = list(song_input.objects.values())
   return JsonResponse(data, safe=False)


def songs_chart(request):
    rows = (
        song_input.objects
        .values("moodCategory")
        .annotate(Total=Count("id"))
        .order_by("moodCategory")
    )
    chart_data = {
        "labels": [row["moodCategory"] for row in rows],
        "counts": [row["Total"] for row in rows],
    }
    return render(request, "songs_chart.html", {"chart_data": chart_data})

def export(request):
    song_queryset = song_input.objects.all()
    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = 'Songs per Mood'
    worksheet.append(["ID", "Date Added", "Song", "Mood",])
    for entry in song_queryset: 
        worksheet.append([entry.id, entry.dateAdded, entry.songAdded, entry.moodCategory])

    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="songlist.xlsx"'
    workbook.save(response)
    return response

