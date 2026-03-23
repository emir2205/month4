from django.urls import path
from blog_app.views import hello_viev, emodji, pic

urlpatterns = [
    path('hello/', hello_viev),
    path('emodji/', emodji),
    path('pic/', pic),
]
