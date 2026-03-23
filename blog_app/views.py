from django.shortcuts import render
from django.http import HttpResponse

def hello_viev(request):
    if request.method == 'GET':
        return HttpResponse('Hello, World!')

def emodji(request):
    if request.method == 'GET':
        return HttpResponse('😀')
    
def pic(request):
    if request.method == 'GET':
        return HttpResponse ('<img src="https://avatars.mds.yandex.net/i?id=676689d726716c81200a03e48744fb42_l-4559382-images-thumbs&n=13">')