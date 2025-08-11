# cakeapp/views.py
from django.shortcuts import render

import cakeapp
from cakeapp.models import Cake


def home(request):
    cakes=Cake.objects.all()
    return render(request, 'cakeapp/home.html',{'cakes':cakes})

