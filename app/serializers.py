from rest_framework import serializers

from app.models import Task
from django.contrib.auth.models  import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'username']
        read_only_fields = ['id']


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'
        read_only_fields = ['owner']


class RegisterTaskSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:
        model  = User
        fields = ['username', 'email', 'password']


    def create(self, validated_data ):
        user = User.objects.create_user(
            user = validated_data['username'],
            email =validated_data['email'],
            password = validated_data['password']
        )

        return user