from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("""
        <h1>Hello from Django!</h1>
        <p>My first Django application.</p>
        <p>Deployment with Capistrano.</p>
    """)