from django.shortcuts import HttpResponse
from .models import Note

def index(request):
    count = Note.objects.count()
    html = f"<h1>Hello from Django + Postgres</h1><p>Note count: {count}</p>"
    return HttpResponse(html)
