from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Expense


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User registration"""
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
    password2 = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})

    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'password', 'password2')

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({'password': 'Passwords do not match.'})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user


class ExpenseSerializer(serializers.ModelSerializer):
    """Serializer for Expense model"""
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Expense
        fields = ('id', 'user', 'username', 'amount', 'category', 'description', 'date', 'created_at')
        read_only_fields = ('id', 'user', 'created_at', 'username')

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)

    def update(self, instance, validated_data):
        instance.amount = validated_data.get('amount', instance.amount)
        instance.category = validated_data.get('category', instance.category)
        instance.description = validated_data.get('description', instance.description)
        instance.date = validated_data.get('date', instance.date)
        instance.save()
        return instance
