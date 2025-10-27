from django.shortcuts import render
from django.http import HttpResponse
import re

def email(request, email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w{2,4}$'
    if re.match(pattern, email):
        return HttpResponse(f"Email recebido: {email}")
    else:
        return HttpResponse("Email inválido", status=400)
