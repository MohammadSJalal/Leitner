from django.urls import path
from .views import *

urlpatterns = [
    path('signup/',AccountSignUpView.as_view() , name='signup'),
    path('signin/',AccountSignInView.as_view() , name='signin'),
]