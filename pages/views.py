from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def homePageView(request):
    return HttpResponse('hello World, my name is Gideon I have tried to learn django soo many times but failed  bu with God all things are possible ')