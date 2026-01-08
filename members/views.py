from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Member
def shortcut(request):
    members = Member.objects.all()
    return render(request, "myfirst.html", {"members": members})