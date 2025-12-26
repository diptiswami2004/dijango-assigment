from django.shortcuts import render
from django.http import JsonResponse
from .models import Rectangle
# Create your views here.
def rectangle_view(request):
    rect=Rectangle(8,4)
    result = []
    for item in rect:
        result.append(item)
    return JsonResponse(result,safe=False)

