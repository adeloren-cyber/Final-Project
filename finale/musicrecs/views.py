from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from .models import song_input, mood

def song(request):
   return HttpResponse("What would you like to add today?")

def moodsong_json(request):
   data = list(song_input.objects.values())
   return JsonResponse(data, safe=False)


