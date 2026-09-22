from django.contrib.auth.decorators import login_required
from django.shortcuts import render,HttpResponse
from django.views import View
from rest_framework.views import APIView
from rest_framework import generics
from django.conf import settings
import Vocab
from Leitner.serializers import UserSerializer


# Create your views here.

class DashboardView(APIView):
    model = settings.AUTH_USER_MODEL
    serializer_class = UserSerializer

    @login_required(login_url='/accounts/login/')
    def get(self,request):
        return render(request,'dashboard.html')

