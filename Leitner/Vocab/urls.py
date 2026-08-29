from django.urls import path
from . import views

app_name = 'Vocab'

urlpatterns = [
    path('', views.VocabView.as_view(), name='vocab'),
]