from rest_framework import serializers
from rest_framework.serializers import Serializer


class HelloSerializer(Serializer):
    name = serializers.CharField(max_length=10)

from rest_framework.serializers import ModelSerializer
from profiles_api.models import UserProfile
from django.contrib.auth.hashers import make_password


class UserProfileSerializer(ModelSerializer):
    """Serializes UserProfile model"""

    class Meta:
        model = UserProfile
        fields = ("id", "email", "name", "password")
        extra_kwargs = {
            "password": {"write_only": True, "style": {"input_type": "password"}}
        }

    def validate_password(self, value: str) -> str:
        return make_password(value)

from .models import ProfileFeedItem


class ProfileFeedItemSerializer(ModelSerializer):
    """Serializes ProfileFeedItem model"""

    user_profile = UserProfileSerializer(read_only=True)

    class Meta:
        model = ProfileFeedItem
        fields = ("id", "user_profile", "status_text", "created_at")
        read_only_fields = ("user_profile",)

from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    """Custom JWT Serializer"""

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["email"] = user.email
        token["name"] = user.get_full_name()
        return token