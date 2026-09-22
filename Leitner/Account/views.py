from typing import cast

from django.contrib.auth import authenticate, login
from django.shortcuts import redirect, render
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from Leitner import serializers
from Leitner.serializers import UserSignInSerializer
from .models import User
"""
superuser : mohammadsjx
password : MSJ40314873
----
sajede | Sj12369874$#@!
----
"""

class AccountSignUpView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        return render(request, 'Account/sign_up.html')

    def post(self, request):
        wants_json = 'application/json' in request.headers.get('Accept', '')

        serializer = serializers.UserSignUpSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            if wants_json:
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return redirect('signin')

        if wants_json:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return render(
            request,
            'Account/sign_up.html',
            {'errors': serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


class AccountSignInView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        return render(request, 'Account/signin.html')

    def post(self, request):
        wants_json = 'application/json' in request.headers.get('Accept', '')

        serializer = UserSignInSerializer(data=request.data)
        if not serializer.is_valid():
            if wants_json:
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            return render(
                request,
                'Account/signin.html',
                {'error': 'Please check your username and password.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        username = serializer.validated_data['username']
        password = serializer.validated_data['password']
        user = authenticate(request=request, username=username, password=password)

        if user is None:
            if wants_json:
                return Response(
                    {'error': 'Invalid username or password'},
                    status=status.HTTP_401_UNAUTHORIZED,
                )
            return render(
                request,
                'Account/signin.html',
                {'error': 'Invalid username or password.'},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        if not user.is_active:
            if wants_json:
                return Response({'error': 'Inactive user'}, status=status.HTTP_403_FORBIDDEN)
            return render(
                request,
                'Account/signin.html',
                {'error': 'This account is inactive.'},
                status=status.HTTP_403_FORBIDDEN,
            )

        login(request, user)

        if wants_json:
            refresh = RefreshToken.for_user(user)
            user = cast(User, user)
            return Response(
                {
                    'access': str(refresh.access_token),
                    'refresh': str(refresh),
                    'user': {
                        'id': user.id,
                        'username': user.username,
                        'email': user.email,
                    },
                },
                status=status.HTTP_200_OK,
            )

        return redirect('Dashboard:dashboard')
