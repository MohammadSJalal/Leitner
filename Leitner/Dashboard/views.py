from django.contrib.auth.decorators import login_required
from django.shortcuts import render,HttpResponse
from django.views import View


# Create your views here.

class DashboardView(View):
    def get(self, request):
        context = {
            'name' : request.user.username,
            'word_learned' : request.user.word_learned,
            'streak' : request.user.streak,

        }
        return render(request,"Dashboard/dashboard.html")
