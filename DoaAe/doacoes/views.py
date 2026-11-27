from django.shortcuts import render


def home(request):
    return render(request, "doacoes/home.html")


def projeto_home(request):
    return render(request, "doacoes/projeto_home.html")

