from django.shortcuts import render
from django.views import View


# Create your views here.

class VocabView(View):
    def get(self, request):
        return render(request,"Account/sign_up.html")