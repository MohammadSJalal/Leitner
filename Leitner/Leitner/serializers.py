from django.db import models
from rest_framework import serializers
from rest_framework.fields import CharField

from Account.models import User
from Vocab.models import VocabularyModel, VocabLabel
import re

class Validator:
    @staticmethod
    def validate_password(password):
        pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$!%*?&]).{8,}$'
        print(re.search(pattern, password))
        if not re.search(pattern, password):
            raise serializers.ValidationError(
                'Password must be at least 8 character and contain letters , digits and special characters')
        return password
    @staticmethod
    def validate_email(email):
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(pattern, email):
            raise serializers.ValidationError("Invalid email address")
        return email
    @staticmethod
    def validate_username(username):
        pattern = r'^[a-zA-Z]+[0-9]*$'
        if not re.match(pattern, username):
            return serializers.ValidationError("Invalid username")
        return username

class UserSignUpSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(style={'input_type': 'password'}, write_only=True,validators=[Validator.validate_password])
    class Meta:
        model = User
        fields = ('username', 'email', 'password','password2')
    def validate(self,data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError('Passwords must match')
        return data
    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user


class UserSignInSerializer(serializers.Serializer):
    username = serializers.CharField(
        max_length=100,
        required=True,
        validators=[Validator.validate_username]
    )
    password = serializers.CharField(
        max_length=120,
        required=True,
        write_only=True,
        style={'input_type': 'password'},
    )
    class Meta:
        model = User
        fields = ('username','password')

class UserSerializer(serializers.ModelSerializer):
    def validate_streak(self,streak):
        if streak < 0:
            raise serializers.ValidationError("Streak must be greater than 0")
        return streak
    def validate_learned(self,learned):
        if learned < 0:
            raise serializers.ValidationError("Learned must be greater than 0")
        return learned
    class Meta:
        model = User
        fields = ('username', 'email','streak','learned')

class VocabularyModelSerializer(serializers.ModelSerializer):
    class Meta:
        models = VocabularyModel
        fields = ('word', 'meaning')

class VocabLabelSerializer(serializers.ModelSerializer):
    class Meta:
        model = VocabLabel
        fields = ("word","user_id","date")
