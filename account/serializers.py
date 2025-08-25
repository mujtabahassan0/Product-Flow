from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import CustomUser

class CustomUserSerializer(serializers.Serializer):
    # uid = serializers.CharField(read_only=True)  # Neo4j UID
    user_id = serializers.CharField(read_only=True)  # Assuming the user ID is also a string
    name = serializers.CharField()
    company_email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    country = serializers.CharField()
    state = serializers.CharField(required=False, allow_blank=True)
    description = serializers.CharField(required=False, allow_blank=True)
    company_website = serializers.URLField(required=False, allow_blank=True)
    created_at = serializers.DateTimeField(read_only=True)  # Include created_at field

    category = serializers.ChoiceField(choices=[
        ('supplier', 'supplier'),
        ('dealer', 'dealer'),
        ('customer', 'customer'),
        ('procurement', 'procurement'),
        (' supplier-chain',' supplier-chain'),
        ('engineering','engineering'),
        ('marketing','marketing')
    ])

    def create(self, validated_data):
        # Hash the password before saving
        password = validated_data.pop('password')
        user = CustomUser(**validated_data)
        user.password = make_password(password)  # Password hashing

        next_id = CustomUser.get_next_user_id()

        user = CustomUser(
            user_id=next_id,
            password=user.password,
            **validated_data
)
        user.save()  # Save using Neomodel's save method
        return user

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            if attr == "password":
                instance.password = make_password(value)  # Hash password if updating
            else:
                setattr(instance, attr, value)
        instance.save()  # Save using Neomodel's save method
        return instance
