from django.contrib.auth import authenticate
from typing import cast
from django.http import HttpResponse
from django.shortcuts import render
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from Leitner.serializers import UserSignInSerializer
from .models import User
from Leitner import serializers

# Create your views here.

class AccountSignUpView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = serializers.UserSignUpSerializer
    permission_classes = [permissions.AllowAny]

class AccountSignInView(generics.GenericAPIView):
    permission_classes = [permissions.AllowAny]         # allow all classes to access to this view
    serializer_class = UserSignInSerializer  # 1. Used by DRF UI for form rendering
    def post(self,request):
        serializer = UserSignInSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']
            user = authenticate(request = request, username=username, password=password)
            if user is None:
                return Response({"error":"invalid username or password"},status=status.HTTP_401_UNAUTHORIZED)
            if not user.is_active:
                return Response({"error":"inactive user"},status=status.HTTP_403_FORBIDDEN)
            refresh = RefreshToken.for_user(user)
            user = cast(User,user)
            return Response({"access":str(refresh.access_token),
                             "refresh":str(refresh),
                             "user": {
                                 "id": user.id,
                                 "username": user.username,
                                 "email": user.email,
                             }
                             },status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

